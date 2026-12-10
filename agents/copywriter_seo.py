"""Agent 3: Copywriter & SEO Agent — generates blog guides, sitemap/robots, and organic distribution kits."""

from __future__ import annotations

import html
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any

from .base import BaseAgent, utc_now_iso
from .web_assets import render_checkout_buttons, render_page_shell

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
    {
        "slug": "consultant-day-rate-vs-full-time-salary-guide",
        "title": "Consultant Day Rate vs Full-Time Salary: How to Compare Offers Properly",
        "description": "Learn why $750/day does not equal a $195,000 salary and how to factor PTO, health benefits, self-employment tax, and bench weeks.",
        "tool_slug": "day-rate-to-salary-converter",
        "tool_label": "Consultant Day Rate to Salary Converter",
        "product_slug": "freelance-pricing-os",
        "sections": [
            (
                "Why 260 Weekdays Is Never Your Real Billable Year",
                "Even busy independent consultants rarely bill more than 190 to 210 days per year once holidays, sick days, client gaps, and business development are factored out.",
            ),
            (
                "Add Back Hidden Employer Costs Before Comparing",
                "A full-time employer pays paid time off, health insurance, equipment, and employer payroll taxes. Subtract those annual costs from gross consulting revenue for an apples-to-apples number.",
            ),
            (
                "Use Day Rates as Anchors for Weekly or Project Tiers",
                "Once you know your minimum viable day rate, package multi-day deliverables into clear 3-tier fixed proposals.",
            ),
        ],
    },
    {
        "slug": "why-client-discounts-destroy-freelance-profit-margins",
        "title": "Why a 15% Client Discount Costs Way More Than 15% of Your Profit",
        "description": "See the math behind discount margin erosion and learn what to offer clients instead of cutting your hourly or project rate.",
        "tool_slug": "client-discount-break-even-calculator",
        "tool_label": "Client Discount vs Margin Calculator",
        "product_slug": "freelance-pricing-os",
        "sections": [
            (
                "Your Delivery Costs Stay Fixed When You Discount",
                "If a $4,000 project costs you $1,600 in delivery time and overhead, a 15% discount ($600 off) drops your profit from $2,400 to $1,800—a 25% profit cut.",
            ),
            (
                "Trade Price Cuts for Scope Adjustments Instead",
                "When a client pushes back on price, never cut the rate for the same deliverable. Move them to a trimmed Tier 1 scope so your effective hourly margin stays untouched.",
            ),
            (
                "When a Small Fast-Pay Credit Actually Works",
                "Offering 5% off for 100% upfront payment improves cash runway without materially hurting annual margin.",
            ),
        ],
    },
    {
        "slug": "upwork-fiverr-paypal-fees-how-much-to-add-to-your-rate",
        "title": "Upwork, Fiverr & PayPal Fees: How Much to Add So You Keep 100% of Your Rate",
        "description": "Stop losing 10% to 20% of your freelance pay to marketplace and payment fees—learn the exact gross-up formula.",
        "tool_slug": "freelance-platform-fee-calculator",
        "tool_label": "Freelance Platform Fee Calculator",
        "product_slug": "freelance-pricing-os",
        "sections": [
            (
                "Why Adding 10% Still Leaves You Short",
                "If you want $1,000 net on a 10% fee platform and bill $1,100, the 10% fee takes $110 and leaves you with $990. Because fees apply to the gross invoice, you must divide by (1 - fee rate).",
            ),
            (
                "Use the Exact Gross-Up Formula",
                "Gross Invoice = (Target Net + Fixed Transaction Fee) / (1 - Percentage Fee). For $1,000 net on a 10% platform, the exact invoice is $1,111.11.",
            ),
            (
                "Bake Processor Overhead Into Your Standard Quote",
                "Instead of itemizing processor fees awkwardly on client invoices, include fee buffers inside your base hourly and project rates.",
            ),
        ],
    },
    {
        "slug": "contractor-vs-full-time-employee-true-cost-breakdown",
        "title": "Contractor vs Full-Time Employee: The Real Cost Math Clients Need to See",
        "description": "Learn how to compare a $95k salaried hire against a freelance retainer by accounting for payroll taxes, benefits, PTO, and overhead.",
        "tool_slug": "contractor-vs-employee-cost-calculator",
        "tool_label": "Contractor vs Employee Cost Calculator",
        "product_slug": "retainer-profit-kit",
        "sections": [
            (
                "Salary Is Only 70% to 75% of Employer Cost",
                "Once an employer pays payroll taxes, health coverage, retirement match, paid vacation, and onboarding overhead, a $95,000 salary typically costs $122,000–$130,000 per year.",
            ),
            (
                "How Freelancers Win Larger Retainers With ROI Math",
                "Framing a $2,500/month retainer against the fully loaded cost of a full-time hire helps founders say yes quickly without budget friction.",
            ),
            (
                "Keep Capacity Boundaries Clear",
                "Define weekly response times and monthly hour caps so you deliver reliable outcomes without acting like an on-call employee.",
            ),
        ],
    },
    {
        "slug": "how-many-retainer-clients-to-replace-your-salary",
        "title": "How Many Monthly Retainer Clients Do You Need to Replace a Full-Time Salary?",
        "description": "Calculate your exact gross MRR target after taxes and overhead—and see how 3 to 5 retainers create calm freelance income.",
        "tool_slug": "saas-mrr-freelance-bridge-calculator",
        "tool_label": "Retainer MRR Salary-Replacement Calculator",
        "product_slug": "retainer-profit-kit",
        "sections": [
            (
                "Start From Spendable Take-Home Pay, Not Gross Revenue",
                "If you want $4,500/month take-home after a 25% tax reserve and $500/month in software expenses, you need $6,500/month in gross recurring revenue.",
            ),
            (
                "The 4-Client Sweet Spot",
                "Four retainers at $1,650–$1,800/month hit $6,600–$7,200 MRR while avoiding both single-client dependency and calendar overload.",
            ),
            (
                "Pair Retainers With a 6-Month Cash Runway",
                "Predictable recurring retainers plus a healthy tax and emergency reserve let you turn down bad-fit projects.",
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
        og_img = f"{base_url}/assets/og-cover.png" if base_url else ""
        blog_index_path.write_text(
            render_page_shell(
                "Freelance Pricing & Finance Guides | SoloMargin",
                "Actionable guides on freelance hourly rates, day rates, discount margins, retainer pricing, tax reserves, and cash runway.",
                "../",
                blog_index_body,
                canonical_url=f"{base_url}/blog/index.html",
                og_image_url=og_img,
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
            checkout_html = render_checkout_buttons(
                prod,
                extra_link_html='<a class="btn btn-secondary" href="../store/index.html">View Store</a>',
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
                {checkout_html}
              </div>
            </article>
            """
            art_canonical = f"{base_url}/blog/{art['slug']}.html"
            art_schema = {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": art["title"],
                "description": art["description"],
                "mainEntityOfPage": art_canonical,
                "author": {"@type": "Organization", "name": "SoloMargin"},
            }
            art_path = blog_dir / f"{art['slug']}.html"
            art_path.write_text(
                render_page_shell(
                    f"{art['title']} | SoloMargin",
                    art["description"],
                    "../",
                    art_body,
                    canonical_url=art_canonical,
                    og_image_url=og_img,
                    json_ld=art_schema,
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

        # RSS 2.0 feed.xml for search engines, aggregators, and automatic syndication
        pub_rfc2822 = format_datetime(datetime.now(timezone.utc))
        rss_items: list[str] = []
        for art in ARTICLES:
            link = f"{base_url}/blog/{art['slug']}.html"
            rss_items.append(
                "  <item>\n"
                f"    <title>{html.escape(art['title'])}</title>\n"
                f"    <link>{html.escape(link)}</link>\n"
                f"    <guid isPermaLink=\"true\">{html.escape(link)}</guid>\n"
                f"    <pubDate>{pub_rfc2822}</pubDate>\n"
                f"    <description>{html.escape(art['description'])}</description>\n"
                "  </item>"
            )
        feed_path = self.dist_dir / "feed.xml"
        feed_path.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0">\n'
            "<channel>\n"
            "  <title>SoloMargin — Freelance Pricing &amp; Finance Guides</title>\n"
            f"  <link>{html.escape(base_url)}/</link>\n"
            "  <description>Free financial calculators and practical pricing guides for freelancers.</description>\n"
            "  <language>en-us</language>\n"
            + "\n".join(rss_items)
            + "\n</channel>\n</rss>\n",
            encoding="utf-8",
        )
        artifacts.append(feed_path)

        # Distribution assets
        artifacts.extend(self._write_distribution_kits(monetization.get("products", []), base_url))

        return {
            "status": "ok",
            "summary": f"{len(ARTICLES)} artículos SEO, sitemap.xml, feed.xml, robots.txt y materiales de distribución generados.",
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

        # 4. Launch Playbook (ready-to-submit directory & community copy)
        playbook = f"""# SoloMargin — Playbook de Lanzamiento Gratuito ($0) para Primeras Ventas

URL pública real: {base_url}/
Tienda Pro: {base_url}/store/index.html

## 1. Directorios Gratuitos de Herramientas (Product Hunt / BetaList / SaaSHub / AlternativeTo)
- **Name:** SoloMargin
- **Tagline (60 chars):** 12 free financial & pricing calculators for freelancers
- **URL:** {base_url}/
- **Description:**
  SoloMargin gives freelancers and solo consultants 12 free, zero-signup financial calculators (Hourly Rate, Upwork/Fiverr/PayPal Fee Gross-Up, Contractor vs Employee Cost, Retainer MRR Bridge, Day Rate vs Salary, 3-Tier Quote Margin, Monthly Retainer, Studio Utilization, Discount Break-Even, Tax Reserve & Runway, Safe-Harbor Quarterly Tax, and Late Invoice Fee + Follow-Up Email Generator). Runs 100% in the browser, with optional $12–$19 formula-driven Excel kits.
- **Topics:** Freelancing, Finance, Productivity, Spreadsheets, Calculators

## 2. Show HN / IndieHackers Post
- **Title:** Show IH: 12 free client-side pricing & margin calculators for freelancers (no signup)
- **Body:**
  I kept seeing freelancers divide their target salary by 2,080 hours, lose 10%–20% to platform fees, or give 15% discounts without realizing how fast their real profit margin collapses.
  So I built SoloMargin ({base_url}/) — 12 completely free browser calculators covering hourly rates, Upwork/Fiverr/PayPal gross-up fees, contractor vs employee ROI, retainer MRR targets, 3-tier quotes, utilization capacity, discount break-even, tax reserves, and overdue invoice follow-ups.
  No login, no email gate. Feedback on the formulas or edge cases is very welcome!

## 3. Publicación de los 8 artículos SEO (Dev.to / Hashnode / Medium)
Sube cada archivo `.md` de `distribution/organic_articles/` respetando el campo `canonical_url` para que los backlinks fortalezcan tu dominio principal en Google.

## 4. Comunidades de Valor (Reddit / LinkedIn / Grupos Freelance)
Responde preguntas reales sobre tarifas, retainers o impuestos compartiendo el cálculo paso a paso y enlazando únicamente la calculadora específica que resuelve esa duda (sin spam).
"""
        playbook_path = self.distribution_dir / "launch_playbook.md"
        playbook_path.write_text(playbook.strip() + "\n", encoding="utf-8")
        written.append(playbook_path)

        return written
