"""Agent 4: QA & Publisher Agent — audits dist/ HTML/links/SEO and verifies .zip + .xlsx formulas."""

from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

from .base import BaseAgent, utc_now_iso, write_json

LINK_RE = re.compile(r'(?:href|src)=["\']([^"\']+)["\']', re.IGNORECASE)
TITLE_RE = re.compile(r"<title>(.+?)</title>", re.IGNORECASE | re.DOTALL)
DESC_RE = re.compile(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']+)["\']', re.IGNORECASE)
H1_RE = re.compile(r"<h1\b[^>]*>(.+?)</h1>", re.IGNORECASE | re.DOTALL)


class QAPublisherAgent(BaseAgent):
    name = "qa_publisher"
    role = "Auditoría QA y Empaquetado"

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        errors: list[str] = []
        warnings: list[str] = []

        settings = self.load_settings()
        required_files = [
            self.dist_dir / "index.html",
            self.dist_dir / "assets" / "styles.css",
            self.dist_dir / "assets" / "app.js",
            self.dist_dir / "store" / "index.html",
            self.dist_dir / "blog" / "index.html",
            self.dist_dir / "sitemap.xml",
            self.dist_dir / "robots.txt",
            self.dist_dir / "feed.xml",
        ]
        indexnow_key = str(settings.get("indexnow_key", "")).strip()
        if indexnow_key:
            required_files.append(self.dist_dir / f"{indexnow_key}.txt")
        for req in required_files:
            if not req.exists() or req.stat().st_size == 0:
                errors.append(f"Missing or empty required web asset: {req.relative_to(self.root_dir)}")

        html_files = sorted(self.dist_dir.rglob("*.html"))
        tools_count = len(list((self.dist_dir / "tools").glob("*.html"))) if (self.dist_dir / "tools").exists() else 0
        blog_count = len([p for p in (self.dist_dir / "blog").glob("*.html") if p.name != "index.html"]) if (self.dist_dir / "blog").exists() else 0

        if tools_count < 8:
            errors.append(f"Expected 8 interactive tool pages in dist/tools/, found {tools_count}")
        if blog_count < 5:
            errors.append(f"Expected 5 blog articles in dist/blog/, found {blog_count}")

        required_images = [
            self.dist_dir / "assets" / "og-cover.png",
            self.products_dir / "covers" / "sistema-costeo-recetas-pro-cover.png",
            self.products_dir / "covers" / "kit-rentabilidad-reposteria-cover.png",
            self.products_dir / "covers" / "control-financiero-restaurante-cover.png",
            self.dist_dir / "assets" / "covers" / "sistema-costeo-recetas-pro-cover.png",
            self.dist_dir / "assets" / "covers" / "kit-rentabilidad-reposteria-cover.png",
            self.dist_dir / "assets" / "covers" / "control-financiero-restaurante-cover.png",
        ]
        for img_path in required_images:
            if not img_path.exists() or img_path.stat().st_size == 0:
                errors.append(f"Missing or empty cover image: {img_path.relative_to(self.root_dir)}")

        broken_links: list[str] = []
        seo_issues: list[str] = []
        for html_file in html_files:
            if html_file.parent == self.dist_dir and html_file.name.startswith("google"):
                continue
            content = html_file.read_text(encoding="utf-8")
            rel_html = str(html_file.relative_to(self.root_dir))
            if not TITLE_RE.search(content):
                seo_issues.append(f"{rel_html}: missing <title>")
            if not DESC_RE.search(content):
                seo_issues.append(f"{rel_html}: missing meta description")
            if not H1_RE.search(content):
                seo_issues.append(f"{rel_html}: missing <h1>")
            if html_file.parent == self.dist_dir / "tools" and "application/ld+json" not in content:
                seo_issues.append(f"{rel_html}: missing JSON-LD structured data")

            for target in LINK_RE.findall(content):
                if target.startswith(("http://", "https://", "mailto:", "tel:", "#", "javascript:")):
                    continue
                clean_target = target.split("#", 1)[0].split("?", 1)[0]
                if not clean_target:
                    continue
                resolved = (html_file.parent / clean_target).resolve()
                if not resolved.exists():
                    broken_links.append(f"{rel_html} -> {target}")

        errors.extend(broken_links)
        errors.extend(seo_issues)

        # Verify all product .zip packages and internal .xlsx formulas + native charts
        monetization = self.load_monetization()
        verified_zips = 0
        total_formulas = 0
        total_charts = 0
        unconfigured_products = 0

        for prod in monetization.get("products", []):
            pp = prod.get("paypal_checkout_url", "")
            cp = prod.get("crypto_checkout_url", "")
            if "REPLACE_WITH_YOUR_" in pp and "REPLACE_WITH_YOUR_" in cp:
                unconfigured_products += 1

            zip_path = self.products_dir / prod["zip_filename"]
            if not zip_path.exists():
                errors.append(f"Missing product zip: {zip_path.relative_to(self.root_dir)}")
                continue

            try:
                with zipfile.ZipFile(zip_path, "r") as zf:
                    bad = zf.testzip()
                    if bad is not None:
                        errors.append(f"Corrupt entry {bad} inside {zip_path.name}")
                        continue
                    xlsx_entries = [n for n in zf.namelist() if n.endswith(".xlsx")]
                    if not xlsx_entries:
                        errors.append(f"No .xlsx workbook found inside {zip_path.name}")
                        continue
                    for xname in xlsx_entries:
                        raw = zf.read(xname)
                        wb = load_workbook(io.BytesIO(raw), data_only=False)
                        formula_count = 0
                        chart_count = 0
                        for ws in wb.worksheets:
                            chart_count += len(getattr(ws, "_charts", []))
                            for row in ws.iter_rows(values_only=True):
                                for val in row:
                                    if isinstance(val, str) and val.startswith("="):
                                        formula_count += 1
                        if formula_count == 0:
                            errors.append(f"{zip_path.name}/{xname} contains zero Excel formulas")
                        if chart_count == 0:
                            errors.append(f"{zip_path.name}/{xname} contains zero native Excel charts")
                        total_formulas += formula_count
                        total_charts += chart_count
                verified_zips += 1
            except Exception as exc:
                errors.append(f"Failed verifying {zip_path.name}: {exc}")

        if unconfigured_products > 0:
            warnings.append(
                f"{unconfigured_products} productos aún tienen enlaces placeholder en config/monetization.json (pendiente pegar links PayPal/Cripto reales)."
            )

        passed = len(errors) == 0
        report_payload = {
            "checked_at": utc_now_iso(),
            "status": "PASS" if passed else "FAIL",
            "html_pages_checked": len(html_files),
            "tools_count": tools_count,
            "blog_articles_count": blog_count,
            "verified_zips": verified_zips,
            "verified_excel_formulas": total_formulas,
            "verified_excel_charts": total_charts,
            "broken_links": broken_links,
            "seo_issues": seo_issues,
            "warnings": warnings,
            "errors": errors,
        }
        qa_path = self.data_dir / "qa_report.json"
        write_json(qa_path, report_payload)
        context["qa_report"] = report_payload

        return {
            "status": "ok" if passed else "error",
            "summary": (
                f"QA {report_payload['status']}: {len(html_files)} HTML sin enlaces rotos, "
                f"{verified_zips} ZIPs, {total_formulas} fórmulas y {total_charts} gráficos Excel verificados."
            ),
            "artifacts": [str(qa_path.relative_to(self.root_dir))],
            "metrics": {
                "qa_status": report_payload["status"],
                "html_pages": len(html_files),
                "verified_zips": verified_zips,
                "excel_formulas": total_formulas,
                "excel_charts": total_charts,
                "warnings": len(warnings),
            },
            "errors": errors,
        }
