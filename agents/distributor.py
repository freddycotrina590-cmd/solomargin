"""Agent 6: Distributor Agent — submits URLs to IndexNow and publishes via official Dev.to/Hashnode APIs."""

from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from .base import BaseAgent, read_json, utc_now_iso, write_json

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.DOTALL)


def _parse_markdown_article(md_path: Path) -> dict[str, Any]:
    raw = md_path.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(raw)
    meta: dict[str, str] = {}
    body = raw
    if m:
        fm_block, body = m.group(1), m.group(2).strip()
        for line in fm_block.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
    tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    return {
        "slug": md_path.stem,
        "title": meta.get("title", md_path.stem.replace("-", " ").title()),
        "description": meta.get("description", ""),
        "canonical_url": meta.get("canonical_url", ""),
        "tags": tags[:4],
        "body_markdown": body,
    }


class DistributorAgent(BaseAgent):
    name = "distributor"
    role = "Distribuidor IndexNow y APIs Oficiales"

    def _state_path(self) -> Path:
        return self.data_dir / "distribution_state.json"

    def _load_sitemap_urls(self) -> list[str]:
        sm_path = self.dist_dir / "sitemap.xml"
        if not sm_path.exists():
            return []
        root = ET.fromstring(sm_path.read_text(encoding="utf-8"))
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = [el.text.strip() for el in root.findall("sm:url/sm:loc", ns) if el.text]
        if not urls:
            urls = [el.text.strip() for el in root.findall(".//loc") if el.text]
        return urls

    def _submit_indexnow(self, base_url: str, key: str, urls: list[str], live: bool) -> dict[str, Any]:
        if not key or not urls:
            return {"status": "skipped", "reason": "Missing indexnow_key or sitemap URLs"}
        parsed = urllib.parse.urlparse(base_url)
        host = parsed.netloc
        payload = {
            "host": host,
            "key": key,
            "keyLocation": f"{base_url.rstrip('/')}/{key}.txt",
            "urlList": urls,
        }
        if not live:
            return {
                "status": "dry-run",
                "url_count": len(urls),
                "host": host,
                "key_location": payload["keyLocation"],
            }

        req = urllib.request.Request(
            "https://api.indexnow.org/indexnow",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "SoloMargin-Bot/1.0"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return {"status": "submitted", "http_status": resp.status, "url_count": len(urls)}
        except urllib.error.HTTPError as exc:
            return {"status": "warning", "http_status": exc.code, "reason": str(exc.reason), "url_count": len(urls)}
        except (urllib.error.URLError, TimeoutError) as exc:
            return {"status": "warning", "reason": str(exc), "url_count": len(urls)}

    def _publish_devto(self, articles_dir: Path, state: dict[str, Any], live: bool) -> dict[str, Any]:
        api_key = os.getenv("DEVTO_API_KEY", "").strip()
        if not api_key:
            return {"status": "awaiting_api_key", "published_count": len(state.get("devto", {}))}
        if not live:
            return {"status": "ready_dry_run", "published_count": len(state.get("devto", {}))}

        devto_state = state.setdefault("devto", {})
        newly_published: list[str] = []
        errors: list[str] = []

        # Sync already-published articles from Dev.to API to avoid duplicates across workflows
        existing_canonicals: set[str] = set()
        existing_titles: set[str] = set()
        try:
            me_req = urllib.request.Request(
                "https://dev.to/api/articles/me?per_page=100",
                headers={"api-key": api_key, "User-Agent": "SoloMargin-Publisher/1.0"},
                method="GET",
            )
            with urllib.request.urlopen(me_req, timeout=15) as me_resp:
                me_articles = json.loads(me_resp.read().decode("utf-8"))
            if isinstance(me_articles, list):
                for item in me_articles:
                    c_url = str(item.get("canonical_url") or "").strip()
                    t_str = str(item.get("title") or "").strip().lower()
                    if c_url:
                        existing_canonicals.add(c_url)
                    if t_str:
                        existing_titles.add(t_str)
                    # Backfill slug into devto_state if canonical matches
                    slug_part = c_url.rstrip("/").rsplit("/", 1)[-1].replace(".html", "")
                    if slug_part and slug_part not in devto_state:
                        devto_state[slug_part] = {
                            "url": item.get("url", ""),
                            "id": item.get("id"),
                            "published_at": item.get("published_at") or utc_now_iso(),
                        }
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError):
            pass

        all_articles = [
            _parse_markdown_article(md_file)
            for md_file in sorted(articles_dir.glob("*.md"))
        ]
        pending = [
            art for art in all_articles
            if art["slug"] not in devto_state
            and art["canonical_url"] not in existing_canonicals
            and art["title"].strip().lower() not in existing_titles
        ]

        # Cap at 2 new articles per run with 32s spacing to stay safely under Dev.to's rate limit
        for idx, art in enumerate(pending[:2]):
            if idx > 0:
                time.sleep(32)
            payload = {
                "article": {
                    "title": art["title"],
                    "published": True,
                    "body_markdown": art["body_markdown"],
                    "tags": art["tags"] or ["freelancing", "productivity"],
                    "canonical_url": art["canonical_url"],
                    "description": art["description"],
                }
            }
            req = urllib.request.Request(
                "https://dev.to/api/articles",
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "api-key": api_key,
                    "User-Agent": "SoloMargin-Publisher/1.0",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=15) as resp:
                    res = json.loads(resp.read().decode("utf-8"))
                devto_state[art["slug"]] = {
                    "url": res.get("url", ""),
                    "id": res.get("id"),
                    "published_at": utc_now_iso(),
                }
                newly_published.append(art["slug"])
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
                errors.append(f"{art['slug']}: {exc}")

        return {
            "status": "ok" if not errors else "warning",
            "newly_published": newly_published,
            "total_published": len(devto_state),
            "errors": errors,
        }

    def _publish_hashnode(self, articles_dir: Path, state: dict[str, Any], live: bool) -> dict[str, Any]:
        token = os.getenv("HASHNODE_TOKEN", "").strip()
        pub_id = os.getenv("HASHNODE_PUBLICATION_ID", "").strip()
        if not token or not pub_id:
            return {"status": "awaiting_api_key", "published_count": len(state.get("hashnode", {}))}
        if not live:
            return {"status": "ready_dry_run", "published_count": len(state.get("hashnode", {}))}

        hn_state = state.setdefault("hashnode", {})
        newly_published: list[str] = []
        errors: list[str] = []
        mutation = """
        mutation PublishPost($input: PublishPostInput!) {
          publishPost(input: $input) {
            post { id url slug }
          }
        }
        """

        for md_file in sorted(articles_dir.glob("*.md")):
            art = _parse_markdown_article(md_file)
            if art["slug"] in hn_state:
                continue
            variables = {
                "input": {
                    "title": art["title"],
                    "publicationId": pub_id,
                    "contentMarkdown": art["body_markdown"],
                    "originalArticleURL": art["canonical_url"],
                    "tags": [{"name": t, "slug": re.sub(r"[^a-z0-9-]+", "-", t.lower())} for t in (art["tags"] or ["freelancing"])],
                }
            }
            req = urllib.request.Request(
                "https://gql.hashnode.com",
                data=json.dumps({"query": mutation, "variables": variables}).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "Authorization": token,
                    "User-Agent": "SoloMargin-Publisher/1.0",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=15) as resp:
                    res = json.loads(resp.read().decode("utf-8"))
                post = ((res.get("data") or {}).get("publishPost") or {}).get("post") or {}
                if post.get("url"):
                    hn_state[art["slug"]] = {
                        "url": post["url"],
                        "id": post.get("id"),
                        "published_at": utc_now_iso(),
                    }
                    newly_published.append(art["slug"])
                else:
                    errors.append(f"{art['slug']}: {res.get('errors', 'Unknown GraphQL response')}")
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
                errors.append(f"{art['slug']}: {exc}")

        return {
            "status": "ok" if not errors else "warning",
            "newly_published": newly_published,
            "total_published": len(hn_state),
            "errors": errors,
        }

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        live = bool(context.get("live_distribute", False))
        settings = self.load_settings()
        base_url = str(settings.get("site_base_url", "")).rstrip("/")
        indexnow_key = str(settings.get("indexnow_key", "")).strip()
        urls = self._load_sitemap_urls()

        state = read_json(
            self._state_path(),
            {"updated_at": utc_now_iso(), "indexnow": {}, "devto": {}, "hashnode": {}},
        )
        indexnow_res = self._submit_indexnow(base_url, indexnow_key, urls, live=live)
        state["indexnow"] = {**indexnow_res, "checked_at": utc_now_iso()}

        articles_dir = self.distribution_dir / "organic_articles"
        devto_res = self._publish_devto(articles_dir, state, live=live) if articles_dir.exists() else {"status": "skipped"}
        hashnode_res = self._publish_hashnode(articles_dir, state, live=live) if articles_dir.exists() else {"status": "skipped"}

        state["updated_at"] = utc_now_iso()
        state["channels_summary"] = {
            "rss_feed": f"{base_url}/feed.xml",
            "indexnow": indexnow_res,
            "devto": devto_res,
            "hashnode": hashnode_res,
        }
        write_json(self._state_path(), state)
        context["distribution_state"] = state

        mode_lbl = "EN VIVO" if live else "DRY-RUN"
        return {
            "status": "ok",
            "summary": (
                f"[{mode_lbl}] IndexNow: {indexnow_res.get('status')} ({len(urls)} URLs) · "
                f"Dev.to: {devto_res.get('status')} · Hashnode: {hashnode_res.get('status')}."
            ),
            "artifacts": [str(self._state_path().relative_to(self.root_dir))],
            "metrics": {
                "live": live,
                "sitemap_urls": len(urls),
                "indexnow_status": indexnow_res.get("status"),
                "devto_status": devto_res.get("status"),
                "hashnode_status": hashnode_res.get("status"),
            },
        }
