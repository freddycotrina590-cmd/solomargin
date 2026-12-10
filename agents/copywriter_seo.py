"""Agent 3: Copywriter & SEO Agent — generates blog guides, sitemap/robots, and organic distribution kits."""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any

from .base import BaseAgent, utc_now_iso
from .web_assets import render_page_shell

ARTICLES = [
    {
        "slug": "how-to-calculate-your-freelance-hourly-rate",
        "title": "How to Calculate Your Freelance Hourly Rate Without Undercharging",
        "description": "Learn the exact formula freelancers use to factor taxes, unbillable admin hours, business expenses, and vacation weeks into a profitable hourly rate.",
        "tool_slug": "freelance-hourly-rate-calculator",
        "tool_label": "Freelance Hourly Rate Calculator",
        "product_slug": "freelance-pricing-os",
        "sections": [
            (
                "Why Dividing a Salary by 2,080 Hours Fails",
                "Most new freelancers divide their desired salary by 2,080 hours (40 hours x 52 weeks). That assumes zero vacation, zero sick days, zero self-employment taxes, and 100% billable utilization—none of which happen in real solo businesses.",
            ),
            (
                "The 4 Variables That Protect Your Margin",
                "Start with your after-tax income goal, add annual business overhead (software, laptop replacement, insurance), divide by (1 - effective tax rate), and then divide by realistic billable hours (typically 20–28 hours per week over 46–48 weeks).",
            ),
            (
                "Add a 15% Profit & Risk Buffer",
                "Once you have your break-even floor, add at least 15% so slow months or unexpected scope revisions never eat into your personal take-home pay. Then turn that hourly baseline into 3-tier project quotes.",
            ),
        ],
    },
    {
        "slug": "how-to-price-monthly-retainers-without-scope-creep",
        "title": "How to Price Monthly Retainers Without Burning Out on Scope Creep",
        "description": "Structure predictable monthly client retainers with clear hour caps, smart commitment discounts, and clean overage billing.",
        "tool_slug": "retainer-pricing-calculator",
        "tool_label": "Monthly Retainer Pricing Calculator",
        "product_slug": "retainer-profit-kit",
        "sections": [
            (
                "Anchor Retainers Around Outcomes + Explicit Hour Caps",
                "Unlimited retainers almost always destroy effective hourly rates. Instead, define a clear monthly hour ceiling (e.g., 10h, 20h, or 35h) paired with a 5% to 15% commitment discount.",
            ),
            (
                "Why Overage Hours Must Never Be Discounted",
                "When a client exceeds their monthly allocation, bill overage hours at your full standard rate (or higher). That keeps urgency healthy and rewards clients for upgrading to the next tier.",
            ),
            (
                "Use a 1-Page Change Order Whenever Scope Expands",
                "Instead of saying no awkwardly, reply with a short Change Order showing exact extra hours and timeline impact. Clients appreciate transparency and your effective rate stays intact.",
            ),
        ],
    },
    {
        "slug": "freelance-tax-reserve-and-runway-guide",
        "title": "The Freelance Tax Reserve & 6-Month Cash Runway System",
        "description": "Avoid tax-season surprises and client desperation by automating your monthly tax reserve and tracking your true cash runway.",
        "tool_slug": "freelance-tax-runway-calculator",
        "tool_label": "Freelance Tax Reserve & Runway Calculator",
        "product_slug": "solopreneur-tax-runway",
        "sections": [
            (
                "Separate Tax Money Before Paying Yourself",
                "Every client invoice looks bigger before taxes. Automatically move 20% to 30% of net pre-tax profit (gross minus deductible business expenses) into a dedicated Tax Savings account.",
            ),
            (
                "Why Cash Runway Gives You Pricing Power",
                "A freelancer with 1 month of savings accepts bad clients and low rates. A freelancer with 6 months of liquid runway can calmly quote full value, enforce late fees, and walk away from bad fits.",
            ),
            (
                "Track Monthly Burn & Quarterly Transfers",
                "Review your personal living burn plus fixed business burn monthly so you always know your exact survival floor in months.",
            ),
        ],
    },
]


class CopywriterSEOAgent(BaseAgent):
    name = "copywriter_seo"
    role = "Agente de Copy, SEO y Distribución"

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        settings = self.load_settings()
        monetization = self.load_monetization()
        base_url = settings.get("site_base_url", "https://tu-usuario.github.io/solomargin").rstrip("/")
        products_by_slug = {p["slug"]: p for p in monetization.get("products", [])}

        blog_dir = self.dist_dir / "blog"
        blog_dir.mkdir(parents=True, exist_ok=True)
        artifacts: list[Path] = []

        # Blog index
        index_cards = []
        for art in ARTICLES:
            index_cards.append(
                f"""
                <article class="card">
                  <span class="pill">GUIDE</span>
                  <h2 style="margin:10px 0 8px;">{html.escape(art['title'])}</h2>
                  <p style="color:var(--muted);">{html.escape(art['description'])}</p>
                  <a class="btn btn-secondary" href="{html.escape(art['slug'])}.html">Read Guide &rarr;</a>
                </article>
                """
            )
        blog_index_body = f"""
        <section class="hero" style="padding-bottom:16px;">
          <div class="hero-badge">Free Playbooks &amp; Pricing Guides</div>
          <h1>SoloMargin Freelance Finance Guides</h1>
          <p class="lead">Actionable pricing, retainer, and cash-flow frameworks paired with free interactive calculators.</p>
        </section>
        <section class="section"><div class="grid grid-3">{''.join(index_cards)}</div></section>
        """
        blog_index_path = blog_dir / "index.html"
        blog_index_path.write_text(
            render_page_shell(
                "Freelance Pricing & Finance Guides | SoloMargin",
                "Actionable guides on freelance hourly rates, retainer pricing, tax reserves, and cash runway.",
                "../",
                blog_index_body,
            ),
            encoding="utf-8",
        )
        artifacts.append(blog_index_path)

        # Individual articles
        for art in ARTICLES:
            prod = products_by_slug[art["product_slug"]]
            sections_html = "".join(
                f"<h2>{html.escape(h)}</h2><p style='color:#cbd5e1;'>{html.escape(p)}</p>"
                for h, p in art["sections"]
            )
            art_body = f"""
            <article class="section" style="max-width:780px; margin:0 auto;">
              <span class="pill">SOLOMARGIN GUIDE</span>
              <h1>{html.escape(art['title'])}</h1>
              <p class="lead" style="margin-left:0;">{html.escape(art['description'])}</p>
              <div class="card" style="margin-bottom:24px;">
                {sections_html}
                <div class="btn-row" style="margin-top:20px;">
                  <a class="btn btn-primary" href="../tools/{html.escape(art['tool_slug'])}.html">Open Free {html.escape(art['tool_label'])} &rarr;</a>
                </div>
              </div>
              <div class="upsell-box">
                <span class="pill">PRO TEMPLATE PACK · ${prod['price_usd']:.0f}</span>
                <h2 style="margin:8px 0 6px;">{html.escape(prod['name'])}</h2>
                <p style="color:var(--muted);">{html.escape(prod['short_desc'])}</p>
                <div class="btn-row">
                  <button class="btn btn-paypal" type="button" onclick="openCheckout('{html.escape(prod['slug'])}', 'paypal')">Buy with PayPal</button>
                  <button class="btn btn-crypto" type="button" onclick="openCheckout('{html.escape(prod['slug'])}', 'crypto')">Buy with Crypto</button>
                  <a class="btn btn-secondary" href="../store/index.html">View Store</a>
                </div>
              </div>
            </article>
            """
            art_path = blog_dir / f"{art['slug']}.html"
            art_path.write_text(
                render_page_shell(
                    f"{art['title']} | SoloMargin",
                    art["description"],
                    "../",
                    art_body,
                ),
                encoding="utf-8",
            )
            artifacts.append(art_path)

        # sitemap.xml and robots.txt
        urls = [
            f"{base_url}/",
            f"{base_url}/store/index.html",
            f"{base_url}/blog/index.html",
        ]
        for html_file in sorted((self.dist_dir / "tools").glob("*.html")):
            urls.append(f"{base_url}/tools/{html_file.name}")
        for art in ARTICLES:
            urls.append(f"{base_url}/blog/{art['slug']}.html")

        today = utc_now_iso()[:10]
        sitemap_entries = "\n".join(
            f"  <url><loc>{html.escape(u)}</loc><lastmod>{today}</lastmod></url>" for u in urls
        )
        sitemap_path = self.dist_dir / "sitemap.xml"
        sitemap_path.write_text(
            f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sitemap_entries}\n</urlset>\n',
            encoding="utf-8",
        )
        artifacts.append(sitemap_path)

        robots_path = self.dist_dir / "robots.txt"
        robots_path.write_text(
            f"User-agent: *\nAllow: /\nSitemap: {base_url}/sitemap.xml\n",
            encoding="utf-8",
        )
        artifacts.append(robots_path)

        # Distribution assets
        artifacts.extend(self._write_distribution_kits(monetization.get("products", []), base_url))

        return {
            "status": "ok",
            "summary": f"{len(ARTICLES)} artículos SEO, sitemap.xml, robots.txt y materiales de distribución generados.",
            "artifacts": [str(p.relative_to(self.root_dir)) for p in artifacts],
            "metrics": {
                "articles_published": len(ARTICLES),
                "sitemap_urls": len(urls),
            },
        }

    def _write_distribution_kits(self, products: list[dict[str, Any]], base_url: str) -> list[Path]:
        org_dir = self.distribution_dir / "organic_articles"
        org_dir.mkdir(parents=True, exist_ok=True)
        written: list[Path] = []

        # 1. Payhip / Gumroad / Crypto listings copy
        listings = ["# Copy-Paste Store Listings (Payhip / Gumroad / NOWPayments)\n"]
        for p in products:
            listings.append(
                f"## {p['name']} — ${p['price_usd']:.0f} USD\n"
                f"- **ZIP file to upload:** `products/{p['zip_filename']}`\n"
                f"- **Short Headline:** {p['short_desc']}\n"
                f"- **Tags:** freelance, excel template, pricing calculator, solopreneur, business kit\n"
                f"- **CTA Bullet:** Instant ZIP download. Works in Microsoft Excel and Google Sheets.\n"
            )
        listings_path = self.distribution_dir / "gumroad_payhip_listings.md"
        listings_path.write_text("\n".join(listings), encoding="utf-8")
        written.append(listings_path)

        # 2. Markdown drafts for Dev.to / Hashnode / Medium
        for art in ARTICLES:
            canonical = f"{base_url}/blog/{art['slug']}.html"
            tool_url = f"{base_url}/tools/{art['tool_slug']}.html"
            md = [
                "---",
                f"title: \"{art['title']}\"",
                f"description: \"{art['description']}\"",
                f"canonical_url: {canonical}",
                "tags: freelancing, productivity, finance, solopreneur",
                "---\n",
                f"# {art['title']}\n",
                f"{art['description']}\n",
            ]
            for h, body in art["sections"]:
                md.append(f"## {h}\n\n{body}\n")
            md.append(f"Try the free interactive tool here: [{art['tool_label']}]({tool_url})\n")
            p = org_dir / f"{art['slug']}.md"
            p.write_text("\n".join(md), encoding="utf-8")
            written.append(p)

        # 3. Social educational threads
        threads = f"""# Educational Social Threads (Value-First, Zero Spam)

## Thread 1 (X / LinkedIn) — Why Your Freelance Hourly Rate Is Probably 30% Too Low
1/ Most freelancers divide their target salary by 2,080 hours. That single mistake quietly costs thousands every year.
2/ Here is the real formula: (Target Net + Annual Expenses) / (1 - Tax Rate) / (Billable Hours/Week * Working Weeks).
3/ Remember: only ~25 hrs/week are actually billable. Admin, sales, and calls take the rest.
4/ We built a free zero-signup calculator to run your numbers in 15 seconds: {base_url}/tools/freelance-hourly-rate-calculator.html

## Thread 2 (LinkedIn / IndieHackers) — Stopping Scope Creep on Monthly Retainers
1/ Unlimited monthly retainers sound attractive to clients—and slowly destroy your margin.
2/ Fix it in 3 steps: cap monthly hours, apply a 5-15% commitment discount, and bill overages at your FULL hourly rate.
3/ Free retainer calculator here: {base_url}/tools/retainer-pricing-calculator.html
"""
        threads_path = self.distribution_dir / "social_threads.md"
        threads_path.write_text(threads.strip() + "\n", encoding="utf-8")
        written.append(threads_path)

        return written
