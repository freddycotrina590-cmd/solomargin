"""HTML/CSS/JS templates for SoloMargin public static website, 8 interactive tools, SEO & CRO."""

from __future__ import annotations

import html
import json
from typing import Any

STYLES_CSS = """
:root {
  --bg: #0b1120;
  --surface: #111827;
  --surface-2: #1e293b;
  --border: #334155;
  --text: #f8fafc;
  --muted: #94a3b8;
  --primary: #10b981;
  --primary-hover: #059669;
  --accent: #38bdf8;
  --warning: #f59e0b;
  --radius: 14px;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: radial-gradient(circle at top right, #172554 0%, var(--bg) 45%);
  color: var(--text);
  line-height: 1.6;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.container { max-width: 1120px; margin: 0 auto; padding: 0 20px; }
header.site-header {
  border-bottom: 1px solid rgba(148,163,184,0.18);
  background: rgba(11,17,32,0.88);
  backdrop-filter: blur(10px);
  position: sticky;
  top: 0;
  z-index: 40;
}
.nav-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 0;
  gap: 16px;
  flex-wrap: wrap;
}
.brand { font-weight: 800; font-size: 1.25rem; color: var(--text); display: flex; align-items: center; gap: 8px; }
.brand span.dot { width: 10px; height: 10px; border-radius: 999px; background: var(--primary); display: inline-block; }
nav.nav-links { display: flex; gap: 18px; flex-wrap: wrap; align-items: center; }
nav.nav-links a { color: var(--muted); font-weight: 500; font-size: 0.95rem; }
nav.nav-links a:hover { color: var(--text); text-decoration: none; }
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 11px 18px;
  border-radius: 10px;
  font-weight: 600;
  font-size: 0.95rem;
  border: 1px solid transparent;
  cursor: pointer;
  transition: transform 0.12s ease, background 0.15s ease;
}
.btn:hover { text-decoration: none; transform: translateY(-1px); }
.btn-primary { background: var(--primary); color: #052e16; }
.btn-primary:hover { background: var(--primary-hover); color: #fff; }
.btn-secondary { background: var(--surface-2); color: var(--text); border-color: var(--border); }
.btn-crypto { background: #1e1b4b; color: #c7d2fe; border-color: #4f46e5; }
.btn-paypal { background: #0284c7; color: #ffffff; border-color: #38bdf8; }
.btn-paypal:hover { background: #0369a1; }
.hero { padding: 56px 0 36px; text-align: center; }
.hero-badge {
  display: inline-block;
  padding: 6px 14px;
  border-radius: 999px;
  background: rgba(16,185,129,0.12);
  border: 1px solid rgba(16,185,129,0.35);
  color: #6ee7b7;
  font-size: 0.85rem;
  font-weight: 600;
  margin-bottom: 16px;
}
h1 { font-size: clamp(2rem, 4vw, 3.1rem); line-height: 1.15; margin: 0 0 16px; }
.lead { color: var(--muted); max-width: 720px; margin: 0 auto 28px; font-size: 1.1rem; }
.grid { display: grid; gap: 20px; }
.grid-3 { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
.grid-2 { grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); }
.card {
  background: rgba(17,24,39,0.92);
  border: 1px solid rgba(148,163,184,0.18);
  border-radius: var(--radius);
  padding: 22px;
}
.card h3, .card h2 { margin-top: 0; }
.cover-img {
  width: 100%;
  height: auto;
  border-radius: 10px;
  border: 1px solid rgba(148,163,184,0.2);
  margin-bottom: 14px;
  display: block;
}
.pill {
  display: inline-block;
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 600;
  background: rgba(56,189,248,0.14);
  color: #7dd3fc;
}
.trust-note { font-size: 0.82rem; color: var(--muted); margin-top: 10px; }
.section { padding: 36px 0; }
.calc-layout { display: grid; grid-template-columns: 1.1fr 0.9fr; gap: 24px; align-items: start; }
@media (max-width: 860px) { .calc-layout { grid-template-columns: 1fr; } }
.field { margin-bottom: 16px; }
.field label { display: block; font-size: 0.9rem; font-weight: 600; margin-bottom: 6px; color: #e2e8f0; }
.field input, .field select {
  width: 100%;
  padding: 10px 12px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: var(--bg);
  color: var(--text);
  font-size: 1rem;
}
.metric-box {
  background: rgba(30,41,59,0.75);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 14px 16px;
  margin-bottom: 12px;
}
.metric-label { font-size: 0.85rem; color: var(--muted); }
.metric-val { font-size: 1.65rem; font-weight: 800; color: #6ee7b7; }
.upsell-box {
  margin-top: 24px;
  border: 1px solid rgba(16,185,129,0.45);
  background: linear-gradient(135deg, rgba(16,185,129,0.12), rgba(56,189,248,0.08));
  border-radius: var(--radius);
  padding: 22px;
}
.faq-item {
  border-top: 1px solid rgba(148,163,184,0.16);
  padding-top: 14px;
  margin-top: 14px;
}
.faq-item h3 { margin: 0 0 6px; font-size: 1.05rem; color: #f8fafc; }
.faq-item p { margin: 0; color: var(--muted); font-size: 0.95rem; }
.btn-row { display: flex; gap: 10px; flex-wrap: wrap; margin-top: 12px; }
.price-tag { font-size: 1.9rem; font-weight: 800; color: #fff; }
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(2,6,23,0.78);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 20px;
  z-index: 90;
}
.modal-backdrop.open { display: flex; }
.modal-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  max-width: 520px;
  width: 100%;
  padding: 24px;
}
.notice {
  background: rgba(245,158,11,0.12);
  border: 1px solid rgba(245,158,11,0.4);
  color: #fde68a;
  padding: 12px 14px;
  border-radius: 10px;
  font-size: 0.9rem;
}
.table-list { width: 100%; border-collapse: collapse; margin-top: 10px; }
.table-list th, .table-list td { text-align: left; padding: 10px 8px; border-bottom: 1px solid rgba(148,163,184,0.15); }
.code-box {
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 14px;
  white-space: pre-wrap;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.88rem;
  color: #e2e8f0;
}
footer.site-footer {
  border-top: 1px solid rgba(148,163,184,0.16);
  margin-top: 48px;
  padding: 28px 0 88px;
  color: var(--muted);
  font-size: 0.9rem;
}
.excel-preview {
  width: 100%;
  border-collapse: collapse;
  margin-top: 14px;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.85rem;
}
.excel-preview th, .excel-preview td {
  border: 1px solid var(--border);
  padding: 9px 12px;
  text-align: left;
}
.excel-preview th { background: #1e293b; color: #94a3b8; font-weight: 700; }
.excel-cell-in { background: rgba(56,189,248,0.14); color: #7dd3fc; font-weight: 700; }
.excel-cell-out { background: rgba(16,185,129,0.14); color: #6ee7b7; font-weight: 700; }
.sticky-cta {
  position: fixed;
  bottom: 14px;
  left: 50%;
  transform: translateX(-50%);
  width: min(960px, calc(100% - 24px));
  background: rgba(15,23,42,0.96);
  border: 1px solid rgba(16,185,129,0.5);
  border-radius: 14px;
  padding: 10px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
  z-index: 60;
  box-shadow: 0 12px 32px rgba(0,0,0,0.45);
}
.sticky-close {
  background: transparent;
  border: 0;
  color: var(--muted);
  font-size: 1.25rem;
  cursor: pointer;
  padding: 2px 6px;
}
"""

EXCEL_WORKBOOK_TABS = [
    ("Freelance Pricing OS", "Rate Calculator, 3-Tier Quote Builder, Annual Profit Planner", "Break-even rate, margin buffer, 3-tier quote anchors, quarterly net"),
    ("Retainer Profit Kit", "Retainer Tier Designer, Scope-Creep Impact, Client Profitability", "10h/20h/35h margins, effective rate erosion, annualized overage value"),
    ("Tax & Runway Tracker", "Monthly Ledger, Quarterly Tax Estimator, 12-Month Runway", "Pre-tax net, 25% tax transfer, 6-month emergency fund surplus/gap"),
]


def _is_valid_external_url(url: str) -> bool:
    return bool(url) and "REPLACE_WITH_YOUR_" not in url and url.startswith(("https://", "http://"))


def build_app_js(products: list[dict[str, Any]]) -> str:
    catalog_map = {
        p["slug"]: {
            "name": p["name"],
            "price_usd": p["price_usd"],
            "paypal_checkout_url": p.get("paypal_checkout_url", ""),
            "crypto_checkout_url": p.get("crypto_checkout_url", ""),
            "configured": bool(p.get("configured", False)),
        }
        for p in products
    }
    catalog_json = json.dumps(catalog_map, indent=2)
    return f"""window.SOLOMARGIN_CATALOG = {catalog_json};

function isValidExternalUrl(url) {{
  if (!url) return false;
  if (url.includes("REPLACE_WITH_YOUR_")) return false;
  return url.startsWith("https://") || url.startsWith("http://");
}}

function openCheckout(slug, channel) {{
  const product = (window.SOLOMARGIN_CATALOG || {{}})[slug];
  if (!product) return;
  const targetUrl = channel === "crypto" ? product.crypto_checkout_url : product.paypal_checkout_url;
  if (isValidExternalUrl(targetUrl)) {{
    window.open(targetUrl, "_blank", "noopener,noreferrer");
    return;
  }}
  const modal = document.getElementById("checkout-modal");
  if (!modal) return;
  document.getElementById("modal-product-title").textContent = product.name + " ($" + product.price_usd + ")";
  document.getElementById("modal-channel-label").textContent =
    channel === "crypto" ? "Cryptocurrency (USDT / BTC / ETH)" : "PayPal / Card (via Payhip)";
  modal.classList.add("open");
}}

function closeCheckoutModal() {{
  const modal = document.getElementById("checkout-modal");
  if (modal) modal.classList.remove("open");
}}

function copyTextById(elementId, btnEl) {{
  const el = document.getElementById(elementId);
  if (!el) return;
  const text = el.innerText || el.textContent || "";
  if (navigator.clipboard && navigator.clipboard.writeText) {{
    navigator.clipboard.writeText(text).then(() => {{
      if (btnEl) {{
        const prev = btnEl.textContent;
        btnEl.textContent = "Copied!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }}
    }});
  }}
}}

function fmtUSD(num) {{
  if (!isFinite(num)) return "$0.00";
  return "$" + num.toLocaleString("en-US", {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
}}

function copyCurrentUrl(btnEl) {{
  if (navigator.clipboard && navigator.clipboard.writeText) {{
    navigator.clipboard.writeText(window.location.href).then(() => {{
      if (btnEl) {{
        const prev = btnEl.textContent;
        btnEl.textContent = "Link Copied!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }}
    }});
  }}
}}
"""


def render_page_shell(
    title: str,
    description: str,
    root_prefix: str,
    body_html: str,
    extra_script: str = "",
    canonical_url: str = "",
    og_image_url: str = "",
    json_ld: dict[str, Any] | list[dict[str, Any]] | None = None,
) -> str:
    esc_title = html.escape(title)
    esc_desc = html.escape(description)
    canonical_tag = f'<link rel="canonical" href="{html.escape(canonical_url)}" />' if canonical_url else ""
    og_url_tag = f'<meta property="og:url" content="{html.escape(canonical_url)}" />' if canonical_url else ""
    og_img_tag = f'<meta property="og:image" content="{html.escape(og_image_url)}" />' if og_image_url else ""
    tw_img_tag = f'<meta name="twitter:image" content="{html.escape(og_image_url)}" />' if og_image_url else ""
    ld_script = (
        f'<script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>'
        if json_ld
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc_title}</title>
  <meta name="description" content="{esc_desc}" />
  {canonical_tag}
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{esc_title}" />
  <meta property="og:description" content="{esc_desc}" />
  {og_url_tag}
  {og_img_tag}
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc_title}" />
  <meta name="twitter:description" content="{esc_desc}" />
  {tw_img_tag}
  {ld_script}
  <link rel="stylesheet" href="{root_prefix}assets/styles.css" />
</head>
<body>
  <header class="site-header">
    <div class="container nav-inner">
      <a class="brand" href="{root_prefix}index.html"><span class="dot"></span>SoloMargin</a>
      <nav class="nav-links">
        <a href="{root_prefix}index.html#tools">Free Tools</a>
        <a href="{root_prefix}store/index.html">Pro Kits</a>
        <a href="{root_prefix}blog/index.html">Guides</a>
        <a class="btn btn-primary" href="{root_prefix}store/index.html">Get Pro Templates</a>
      </nav>
    </div>
  </header>

  <main class="container">
    {body_html}
  </main>

  <div id="checkout-modal" class="modal-backdrop" onclick="if(event.target===this) closeCheckoutModal()">
    <div class="modal-card">
      <h3 id="modal-product-title">Pro Kit Checkout</h3>
      <p style="color: var(--muted); margin-top: 0;">Selected method: <strong id="modal-channel-label">PayPal</strong></p>
      <div class="notice">
        Checkout link is being updated. Please use the PayPal or Card checkout button on the product card.
      </div>
      <div class="btn-row" style="margin-top: 16px;">
        <button class="btn btn-secondary" type="button" onclick="closeCheckoutModal()">Close</button>
      </div>
    </div>
  </div>

  <footer class="site-footer">
    <div class="container" style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px;">
      <div><strong>SoloMargin</strong> — Free calculators &amp; formula-driven Excel systems for freelancers.</div>
      <div>Instant ZIP Delivery · Secure PayPal &amp; Card Checkout</div>
    </div>
  </footer>
  <script src="{root_prefix}assets/app.js"></script>
  {extra_script}
</body>
</html>
"""


def render_checkout_buttons(product: dict[str, Any], extra_link_html: str = "") -> str:
    """Render clean CRO checkout buttons, showing Crypto only when an active crypto URL is configured."""
    slug = html.escape(product["slug"])
    price = product["price_usd"]
    paypal_url = product.get("paypal_checkout_url", "")
    crypto_url = product.get("crypto_checkout_url", "")

    buttons: list[str] = []
    if _is_valid_external_url(paypal_url):
        buttons.append(
            f'<button class="btn btn-paypal" type="button" onclick="openCheckout(\'{slug}\', \'paypal\')">Buy Now — PayPal or Card (${price:.0f})</button>'
        )
    if _is_valid_external_url(crypto_url):
        buttons.append(
            f'<button class="btn btn-crypto" type="button" onclick="openCheckout(\'{slug}\', \'crypto\')">Pay with Crypto (${price:.0f})</button>'
        )
    if not buttons:
        buttons.append(
            f'<button class="btn btn-paypal" type="button" onclick="openCheckout(\'{slug}\', \'paypal\')">Buy Now (${price:.0f})</button>'
        )
    if extra_link_html:
        buttons.append(extra_link_html)

    return (
        f'<div class="btn-row">{"".join(buttons)}</div>'
        '<div class="trust-note">Instant ZIP download · Works in Excel &amp; Google Sheets · Secure PayPal &amp; Card checkout</div>'
    )


def render_upsell_card(product: dict[str, Any], headline: str, root_prefix: str = "../") -> str:
    name = html.escape(product["name"])
    desc = html.escape(product["short_desc"])
    price = product["price_usd"]
    btns = render_checkout_buttons(
        product,
        extra_link_html=f'<a class="btn btn-secondary" href="{root_prefix}store/index.html">See what\'s inside</a>',
    )
    return f"""
    <div class="upsell-box">
      <span class="pill">PRO DOWNLOADABLE KIT · ${price:.0f}</span>
      <h2 style="margin: 10px 0 6px;">{html.escape(headline)}</h2>
      <p style="color: var(--muted); margin: 0 0 12px;"><strong>{name}:</strong> {desc}</p>
      {btns}
    </div>
    """


def render_faq_and_links(
    formula_text: str,
    faqs: list[tuple[str, str]],
    related_links: list[tuple[str, str]],
) -> tuple[str, dict[str, Any]]:
    faq_html = "".join(
        f'<div class="faq-item"><h3>{html.escape(q)}</h3><p>{html.escape(a)}</p></div>'
        for q, a in faqs
    )
    rel_html = "".join(
        f'<a class="btn btn-secondary" href="{html.escape(href)}">{html.escape(label)}</a>'
        for label, href in related_links
    )
    section = f"""
    <section class="section">
      <div class="card">
        <h2>How This Formula Works &amp; Frequently Asked Questions</h2>
        <p style="color:#cbd5e1;">{html.escape(formula_text)}</p>
        {faq_html}
        <div style="margin-top:20px;">
          <strong style="font-size:0.9rem; color:var(--muted);">Related Free Calculators:</strong>
          <div class="btn-row">{rel_html}</div>
        </div>
      </div>
    </section>
    """
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }
    return section, faq_schema


def render_home_page(
    opportunities: list[dict[str, Any]],
    products: list[dict[str, Any]],
    base_url: str = "",
) -> str:
    tool_cards = []
    for opp in opportunities:
        tool_cards.append(
            f"""
            <div class="card">
              <span class="pill">FREE CALCULATOR</span>
              <h3 style="margin:10px 0 8px;">{html.escape(opp['title'])}</h3>
              <p style="color:var(--muted); font-size:0.95rem;">{html.escape(opp['conversion_angle'])}</p>
              <a class="btn btn-secondary" href="tools/{html.escape(opp['tool_slug'])}.html">Launch Calculator &rarr;</a>
            </div>
            """
        )

    product_cards = []
    for prod in products:
        slug = html.escape(prod["slug"])
        price = prod["price_usd"]
        btns = render_checkout_buttons(prod)
        product_cards.append(
            f"""
            <div class="card">
              <img class="cover-img" src="assets/covers/{slug}-cover.png" alt="{html.escape(prod['name'])} cover" width="1200" height="800" loading="lazy" />
              <span class="pill">{html.escape(prod.get('badge', 'PRO KIT'))}</span>
              <h3 style="margin:10px 0 6px;">{html.escape(prod['name'])}</h3>
              <div class="price-tag">${price:.0f}</div>
              <p style="color:var(--muted); font-size:0.95rem;">{html.escape(prod['short_desc'])}</p>
              {btns}
            </div>
            """
        )

    body = f"""
    <section class="hero">
      <div class="hero-badge">12 Free Client-Side Calculators · Instant Pro Excel Kits</div>
      <h1>Price Your Freelance Work With Real Margin</h1>
      <p class="lead">Stop guessing hourly rates, losing money to platform fees, or underpricing discounts. Run your numbers free in seconds, or grab our ready-to-use Excel &amp; template systems.</p>
      <div class="btn-row" style="justify-content:center;">
        <a class="btn btn-primary" href="#tools">Try 12 Free Calculators</a>
        <a class="btn btn-secondary" href="store/index.html">Browse Pro Kits ($12–$19)</a>
      </div>
    </section>

    <section id="tools" class="section">
      <h2>12 Free Financial Calculators for Freelancers</h2>
      <div class="grid grid-3">{''.join(tool_cards)}</div>
    </section>

    <section class="section">
      <h2>Pro Downloadable Systems (Instant ZIP)</h2>
      <div class="grid grid-3">{''.join(product_cards)}</div>
    </section>

    <section class="section card">
      <h2>Learn the Exact Pricing &amp; Margin Formulas</h2>
      <p style="color:var(--muted);">Read our step-by-step playbooks on hourly rates, platform fees, day-rate comparisons, discounts, retainers, and cash runway.</p>
      <a class="btn btn-secondary" href="blog/index.html">Read Freelance Finance Guides &rarr;</a>
    </section>
    """
    canonical = f"{base_url}/" if base_url else ""
    og_img = f"{base_url}/assets/og-cover.png" if base_url else ""
    return render_page_shell(
        title="SoloMargin — 12 Free Freelance Pricing Calculators & Pro Excel Kits",
        description="12 free freelance hourly rate, Upwork/PayPal fee, day rate vs salary, discount break-even, retainer pricing, utilization, tax runway, and late invoice calculators plus Excel business kits.",
        root_prefix="",
        body_html=body,
        canonical_url=canonical,
        og_image_url=og_img,
    )


def render_store_page(
    products: list[dict[str, Any]],
    catalog_items: dict[str, dict[str, Any]],
    base_url: str = "",
) -> str:
    cards = []
    offers_ld = []
    for prod in products:
        slug = prod["slug"]
        meta = catalog_items.get(slug, {})
        files_li = "".join(f"<li><code>{html.escape(f)}</code></li>" for f in meta.get("files", []))
        price = prod["price_usd"]
        btns = render_checkout_buttons(prod)
        cards.append(
            f"""
            <div class="card">
              <img class="cover-img" src="../assets/covers/{html.escape(slug)}-cover.png" alt="{html.escape(prod['name'])} cover" width="1200" height="800" loading="lazy" />
              <span class="pill">{html.escape(prod.get('badge', 'PRO KIT'))}</span>
              <h2 style="margin:10px 0 4px;">{html.escape(prod['name'])}</h2>
              <div class="price-tag">${price:.0f} <span style="font-size:0.9rem;color:var(--muted);font-weight:400;">one-time · lifetime updates</span></div>
              <p style="color:var(--muted);">{html.escape(prod['short_desc'])}</p>
              <strong style="font-size:0.9rem;">Included inside <code>{html.escape(prod['zip_filename'])}</code>:</strong>
              <ul style="color:#cbd5e1; font-size:0.9rem;">{files_li}</ul>
              {btns}
            </div>
            """
        )
        offers_ld.append(
            {
                "@context": "https://schema.org",
                "@type": "Product",
                "name": prod["name"],
                "description": prod["short_desc"],
                "offers": {
                    "@type": "Offer",
                    "priceCurrency": "USD",
                    "price": f"{price:.2f}",
                    "availability": "https://schema.org/InStock",
                    "url": prod.get("paypal_checkout_url", ""),
                },
            }
        )

    tab_rows = "".join(
        f"<tr><td><strong>{html.escape(k)}</strong></td><td>{html.escape(t)}</td><td style='color:var(--muted);'>{html.escape(f)}</td></tr>"
        for k, t, f in EXCEL_WORKBOOK_TABS
    )

    body = f"""
    <section class="hero" style="padding-bottom:16px;">
      <div class="hero-badge">Instant Digital Download · Works in Excel &amp; Google Sheets</div>
      <h1>SoloMargin Pro Business Kits</h1>
      <p class="lead">Formula-driven Excel workbooks, client proposal templates, and email scripts built to pay for themselves on your very next client quote.</p>
    </section>
    <section class="section">
      <div class="grid grid-3">{''.join(cards)}</div>
    </section>
    <section class="section">
      <div class="card">
        <h2>Inside the Excel Workbooks</h2>
        <p style="color:var(--muted);">Every kit includes pre-linked sheets with color-coded input cells, live Excel formulas, and zero macros required.</p>
        <table class="table-list">
          <thead><tr><th>Pro Kit</th><th>Included Excel Tabs</th><th>Automated Formulas</th></tr></thead>
          <tbody>{tab_rows}</tbody>
        </table>
        <h3 style="margin-top:22px;">Preview Inside the Excel Workbook (Blue = Edit, Green = Live Formula)</h3>
        <table class="excel-preview">
          <thead><tr><th>Cell</th><th>Parameter / Formula</th><th>Sample Value / Formula</th></tr></thead>
          <tbody>
            <tr><td>B4</td><td>Target Annual Net Income ($)</td><td class="excel-cell-in">$85,000.00</td></tr>
            <tr><td>B6</td><td>Effective Tax Rate (%)</td><td class="excel-cell-in">25.0%</td></tr>
            <tr><td>B10</td><td>Annual Gross Revenue Needed ($)</td><td class="excel-cell-out">=IFERROR((B4+(B5*12))/(1-B6),0)</td></tr>
            <tr><td>B13</td><td>Recommended Hourly Rate ($)</td><td class="excel-cell-out">=B12*(1+B9)</td></tr>
          </tbody>
        </table>
      </div>
    </section>
    <section class="section">
      <div class="card">
        <h2>Free Web Calculator vs. Pro Excel Kit</h2>
        <table class="table-list">
          <thead><tr><th>Capability</th><th>Free Calculators</th><th>Pro Excel Kits ($12–$19)</th></tr></thead>
          <tbody>
            <tr><td>Quick single-scenario calculation</td><td>Included</td><td>Included</td></tr>
            <tr><td>Save client-by-client history &amp; multi-tab links</td><td style="color:var(--muted);">Session only</td><td style="color:#6ee7b7;">Full Excel + Google Sheets</td></tr>
            <tr><td>Client proposal, change order &amp; rate-increase scripts</td><td style="color:var(--muted);">—</td><td style="color:#6ee7b7;">Included (.md templates)</td></tr>
          </tbody>
        </table>
      </div>
    </section>
    """
    canonical = f"{base_url}/store/index.html" if base_url else ""
    og_img = f"{base_url}/assets/og-cover.png" if base_url else ""
    return render_page_shell(
        title="Pro Freelance Excel Kits & Templates | SoloMargin Store",
        description="Download formula-driven freelance pricing, retainer profit, and tax runway Excel kits. Instant ZIP delivery via PayPal & Card checkout.",
        root_prefix="../",
        body_html=body,
        canonical_url=canonical,
        og_image_url=og_img,
        json_ld=offers_ld,
    )


def _tool_shell(
    slug: str,
    title: str,
    description: str,
    body: str,
    script: str,
    formula_text: str,
    faqs: list[tuple[str, str]],
    related: list[tuple[str, str]],
    base_url: str,
    upsell_product: dict[str, Any] | None = None,
) -> str:
    faq_section, faq_schema = render_faq_and_links(formula_text, faqs, related)
    if upsell_product:
        p_slug = html.escape(upsell_product["slug"])
        p_name = html.escape(upsell_product["name"])
        p_price = upsell_product["price_usd"]
        cta_btn = f'<button class="btn btn-primary" style="padding:7px 14px; font-size:0.85rem;" type="button" onclick="openCheckout(\'{p_slug}\', \'paypal\')">Get Pro Kit (${p_price:.0f})</button>'
        cta_label = f"<strong>Save this system in Excel:</strong> {p_name} (${p_price:.0f})"
    else:
        cta_btn = '<a class="btn btn-primary" style="padding:7px 14px; font-size:0.85rem;" href="../store/index.html">Browse Pro Excel Kits ($12–$19)</a>'
        cta_label = "<strong>Upgrade to Excel + Templates:</strong> Save every client quote &amp; tax ledger"
    sticky_html = f"""
    <div id="sticky-cta" class="sticky-cta">
      <div style="font-size:0.9rem;">{cta_label}</div>
      <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
        <button class="btn btn-secondary" style="padding:7px 12px; font-size:0.85rem;" type="button" onclick="copyCurrentUrl(this)">Copy Calculator Link</button>
        {cta_btn}
        <button class="sticky-close" type="button" aria-label="Close" onclick="document.getElementById('sticky-cta').style.display='none'">&times;</button>
      </div>
    </div>
    """
    canonical = f"{base_url}/tools/{slug}.html" if base_url else ""
    og_img = f"{base_url}/assets/og-cover.png" if base_url else ""
    app_schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": title.split("|")[0].strip(),
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Any",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }
    return render_page_shell(
        title=title,
        description=description,
        root_prefix="../",
        body_html=body + faq_section + sticky_html,
        extra_script=script,
        canonical_url=canonical,
        og_image_url=og_img,
        json_ld=[app_schema, faq_schema],
    )


def render_tool_pages(
    products_by_slug: dict[str, dict[str, Any]],
    base_url: str = "",
) -> dict[str, str]:
    """Return mapping of tool_slug -> full HTML content for all 8 calculators."""
    pages: dict[str, str] = {}
    p1 = products_by_slug["freelance-pricing-os"]
    p2 = products_by_slug["retainer-profit-kit"]
    p3 = products_by_slug["solopreneur-tax-runway"]

    # 1. Freelance Hourly Rate Calculator
    body1 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Freelance Hourly Rate Calculator</h1>
      <p class="lead" style="margin-left:0;">Calculate your true minimum break-even rate and recommended rate after taxes, expenses, and non-billable time.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="hr-income">Target Annual Take-Home Income ($)</label><input id="hr-income" type="number" value="85000" min="0" oninput="calcHourly()"></div>
          <div class="field"><label for="hr-exp">Monthly Business Expenses ($)</label><input id="hr-exp" type="number" value="650" min="0" oninput="calcHourly()"></div>
          <div class="field"><label for="hr-tax">Estimated Tax Rate (%)</label><input id="hr-tax" type="number" value="25" min="0" max="70" oninput="calcHourly()"></div>
          <div class="field"><label for="hr-weeks">Working Weeks per Year</label><input id="hr-weeks" type="number" value="48" min="1" max="52" oninput="calcHourly()"></div>
          <div class="field"><label for="hr-hours">Billable Hours per Week</label><input id="hr-hours" type="number" value="25" min="1" max="80" oninput="calcHourly()"></div>
          <div class="field"><label for="hr-margin">Profit &amp; Risk Buffer (%)</label><input id="hr-margin" type="number" value="15" min="0" max="100" oninput="calcHourly()"></div>
        </div>
        <div>
          <div class="card" id="hr-summary">
            <div class="metric-box"><div class="metric-label">Recommended Hourly Rate</div><div class="metric-val" id="out-rec-hr">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Minimum Break-Even Floor</div><div class="metric-val" id="out-min-hr" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Recommended Day Rate (8h)</div><div class="metric-val" id="out-day">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Annual Gross Revenue Target</div><div class="metric-val" id="out-gross" style="font-size:1.3rem;">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('hr-summary', this)">Copy Rate Breakdown</button>
          </div>
          {render_upsell_card(p1, "Turn This Rate Into Winning Client Proposals")}
        </div>
      </div>
    </section>
    """
    script1 = """<script>
    function calcHourly() {
      const net = parseFloat(document.getElementById('hr-income').value) || 0;
      const exp = parseFloat(document.getElementById('hr-exp').value) || 0;
      const tax = Math.min(0.85, (parseFloat(document.getElementById('hr-tax').value) || 0) / 100);
      const weeks = Math.max(1, parseFloat(document.getElementById('hr-weeks').value) || 1);
      const hrs = Math.max(1, parseFloat(document.getElementById('hr-hours').value) || 1);
      const margin = (parseFloat(document.getElementById('hr-margin').value) || 0) / 100;
      const gross = (net + exp * 12) / (1 - tax);
      const billableHours = weeks * hrs;
      const minHr = gross / billableHours;
      const recHr = minHr * (1 + margin);
      document.getElementById('out-min-hr').textContent = fmtUSD(minHr) + '/hr';
      document.getElementById('out-rec-hr').textContent = fmtUSD(recHr) + '/hr';
      document.getElementById('out-day').textContent = fmtUSD(recHr * 8);
      document.getElementById('out-gross').textContent = fmtUSD(gross);
    }
    calcHourly();
    </script>"""
    pages["freelance-hourly-rate-calculator"] = _tool_shell(
        "freelance-hourly-rate-calculator",
        "Freelance Hourly Rate Calculator (Free) | SoloMargin",
        "Calculate your break-even and recommended freelance hourly and day rate after taxes, business expenses, and vacation weeks.",
        body1,
        script1,
        "Break-even Hourly Rate = ((Target Annual Net + Annual Business Expenses) / (1 - Tax Rate)) / (Working Weeks × Billable Hours/Week). Recommended Rate adds your profit buffer.",
        [
            ("How many billable hours per week should a freelancer use?", "Most solo consultants bill 20 to 28 hours per week because sales, admin, proposals, and invoicing take 30% to 40% of a full workweek."),
            ("Why shouldn't I divide my target salary by 2,080 hours?", "Dividing by 2,080 assumes zero vacation, zero unpaid admin time, and zero self-employment overhead—which underprices your services by 30%+."),
            ("What profit buffer percentage is recommended?", "A 15% to 25% buffer protects your take-home income against slow months, software price hikes, and unbilled revisions."),
        ],
        [
            ("Day Rate vs Salary Converter", "day-rate-to-salary-converter.html"),
            ("3-Tier Project Quote Calculator", "project-quote-margin-calculator.html"),
            ("Discount Break-Even Calculator", "client-discount-break-even-calculator.html"),
        ],
        base_url,
    )

    # 2. Project Quote & Margin Calculator
    body2 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Project Quote &amp; Margin Calculator</h1>
      <p class="lead" style="margin-left:0;">Price fixed-fee projects with a scope-creep safety buffer and instant 3-tier quote anchors.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="pq-rate">Your Target Hourly Rate ($)</label><input id="pq-rate" type="number" value="95" min="1" oninput="calcQuote()"></div>
          <div class="field"><label for="pq-cost">Internal Delivery Cost ($/hr)</label><input id="pq-cost" type="number" value="35" min="0" oninput="calcQuote()"></div>
          <div class="field"><label for="pq-discovery">Discovery &amp; Planning Hours</label><input id="pq-discovery" type="number" value="6" min="0" oninput="calcQuote()"></div>
          <div class="field"><label for="pq-build">Core Build / Delivery Hours</label><input id="pq-build" type="number" value="28" min="0" oninput="calcQuote()"></div>
          <div class="field"><label for="pq-qa">Revisions, QA &amp; Handover Hours</label><input id="pq-qa" type="number" value="8" min="0" oninput="calcQuote()"></div>
          <div class="field"><label for="pq-buffer">Scope-Creep Risk Buffer (%)</label><input id="pq-buffer" type="number" value="15" min="0" max="100" oninput="calcQuote()"></div>
        </div>
        <div>
          <div class="card" id="pq-summary">
            <div class="metric-box"><div class="metric-label">Tier 1 · Essentials Quote</div><div class="metric-val" id="pq-t1" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Tier 2 · Recommended Full Scope</div><div class="metric-val" id="pq-t2">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Tier 3 · VIP Priority (+30% Speed &amp; Support)</div><div class="metric-val" id="pq-t3">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Projected Gross Margin (Tier 2)</div><div class="metric-val" id="pq-margin" style="font-size:1.3rem;">0%</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('pq-summary', this)">Copy 3-Tier Quote</button>
          </div>
          {render_upsell_card(p2, "Protect Every Fixed Quote From Scope Creep")}
        </div>
      </div>
    </section>
    """
    script2 = """<script>
    function calcQuote() {
      const rate = parseFloat(document.getElementById('pq-rate').value) || 0;
      const cost = parseFloat(document.getElementById('pq-cost').value) || 0;
      const h1 = parseFloat(document.getElementById('pq-discovery').value) || 0;
      const h2 = parseFloat(document.getElementById('pq-build').value) || 0;
      const h3 = parseFloat(document.getElementById('pq-qa').value) || 0;
      const buf = (parseFloat(document.getElementById('pq-buffer').value) || 0) / 100;
      const totalH = h1 + h2 + h3;
      const t2 = totalH * rate * (1 + buf);
      const t1 = (h1 + h2 * 0.8) * rate * (1 + buf * 0.5);
      const t3 = t2 * 1.3;
      const totalCost = totalH * cost;
      const margin = t2 > 0 ? ((t2 - totalCost) / t2) * 100 : 0;
      document.getElementById('pq-t1').textContent = fmtUSD(t1);
      document.getElementById('pq-t2').textContent = fmtUSD(t2);
      document.getElementById('pq-t3').textContent = fmtUSD(t3);
      document.getElementById('pq-margin').textContent = margin.toFixed(1) + '%';
    }
    calcQuote();
    </script>"""
    pages["project-quote-margin-calculator"] = _tool_shell(
        "project-quote-margin-calculator",
        "Project Quote & Margin Calculator (Free) | SoloMargin",
        "Build 3-tier fixed-fee project quotes with scope-creep buffers and real gross margin calculations.",
        body2,
        script2,
        "Recommended Quote = (Discovery + Build + QA Hours) × Target Hourly Rate × (1 + Scope-Creep Buffer). Gross Margin = (Quote - Delivery Cost) / Quote.",
        [
            ("Why send 3 pricing tiers instead of 1 flat quote?", "Three-tier proposals shift the client's question from 'yes or no' to 'which option fits best,' lifting average deal size by 15%–30%."),
            ("What scope-creep buffer should I include on fixed-fee projects?", "Use 10% for well-defined repeat work and 15%–25% for custom builds with multiple stakeholders."),
            ("What is a healthy gross margin for solo studios?", "Aim for 60%+ gross margin after direct contractor or delivery time costs so overhead and profit remain healthy."),
        ],
        [
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
            ("Monthly Retainer Calculator", "retainer-pricing-calculator.html"),
            ("Studio Utilization Calculator", "agency-utilization-rate-calculator.html"),
        ],
        base_url,
    )

    # 3. Retainer Pricing Calculator
    body3 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Monthly Retainer Pricing Calculator</h1>
      <p class="lead" style="margin-left:0;">Package recurring monthly retainers with smart commitment discounts and automatic overage rates.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="rt-rate">Standard Hourly Rate ($)</label><input id="rt-rate" type="number" value="95" min="1" oninput="calcRetainer()"></div>
          <div class="field"><label for="rt-hours">Monthly Hours Included</label><input id="rt-hours" type="number" value="20" min="1" oninput="calcRetainer()"></div>
          <div class="field"><label for="rt-disc">Retainer Commitment Discount (%)</label><input id="rt-disc" type="number" value="10" min="0" max="50" oninput="calcRetainer()"></div>
          <div class="field"><label for="rt-over">Extra Overage Hours (Scenario)</label><input id="rt-over" type="number" value="3" min="0" oninput="calcRetainer()"></div>
        </div>
        <div>
          <div class="card" id="rt-summary">
            <div class="metric-box"><div class="metric-label">Monthly Retainer Fee</div><div class="metric-val" id="rt-fee">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Client Annual Savings</div><div class="metric-val" id="rt-save" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Effective Rate Inside Retainer</div><div class="metric-val" id="rt-eff">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Total Month w/ Overage (at Full Rate)</div><div class="metric-val" id="rt-total" style="font-size:1.3rem;">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('rt-summary', this)">Copy Retainer Proposal Numbers</button>
          </div>
          {render_upsell_card(p2, "Package Monthly Retainers Without Burnout")}
        </div>
      </div>
    </section>
    """
    script3 = """<script>
    function calcRetainer() {
      const rate = parseFloat(document.getElementById('rt-rate').value) || 0;
      const hrs = parseFloat(document.getElementById('rt-hours').value) || 0;
      const disc = (parseFloat(document.getElementById('rt-disc').value) || 0) / 100;
      const over = parseFloat(document.getElementById('rt-over').value) || 0;
      const eff = rate * (1 - disc);
      const fee = eff * hrs;
      const annualSave = (rate * hrs - fee) * 12;
      const total = fee + over * rate;
      document.getElementById('rt-fee').textContent = fmtUSD(fee) + '/mo';
      document.getElementById('rt-save').textContent = fmtUSD(annualSave) + '/yr';
      document.getElementById('rt-eff').textContent = fmtUSD(eff) + '/hr';
      document.getElementById('rt-total').textContent = fmtUSD(total);
    }
    calcRetainer();
    </script>"""
    pages["retainer-pricing-calculator"] = _tool_shell(
        "retainer-pricing-calculator",
        "Monthly Retainer Pricing Calculator (Free) | SoloMargin",
        "Calculate recurring monthly retainer pricing, client savings, and overage billing rates.",
        body3,
        script3,
        "Monthly Retainer Fee = Standard Hourly Rate × (1 - Commitment Discount) × Included Monthly Hours. Extra hours beyond the cap are billed at your full standard rate.",
        [
            ("Should unused retainer hours roll over to the next month?", "Usually no—or cap rollover at 10% for 30 days max—because you reserved capacity for that client."),
            ("What discount makes sense for monthly retainers?", "A 5% to 15% discount in exchange for a 3-to-6 month commitment rewards predictability without hurting your margin."),
            ("How do I prevent unlimited work inside a retainer?", "Always state a strict monthly hour cap and an explicit overage rate in writing before starting."),
        ],
        [
            ("Project Quote Calculator", "project-quote-margin-calculator.html"),
            ("Studio Utilization Calculator", "agency-utilization-rate-calculator.html"),
            ("Discount Break-Even Calculator", "client-discount-break-even-calculator.html"),
        ],
        base_url,
    )

    # 4. Freelance Tax Reserve & Runway Calculator
    body4 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Freelance Tax Reserve &amp; Runway Calculator</h1>
      <p class="lead" style="margin-left:0;">Know exactly how much to set aside for taxes every month and how many months of emergency runway you have.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="tx-rev">Average Monthly Gross Revenue ($)</label><input id="tx-rev" type="number" value="6500" min="0" oninput="calcTax()"></div>
          <div class="field"><label for="tx-biz">Monthly Business Expenses ($)</label><input id="tx-biz" type="number" value="550" min="0" oninput="calcTax()"></div>
          <div class="field"><label for="tx-pers">Monthly Personal Living Burn ($)</label><input id="tx-pers" type="number" value="2800" min="0" oninput="calcTax()"></div>
          <div class="field"><label for="tx-rate">Effective Tax Reserve Rate (%)</label><input id="tx-rate" type="number" value="25" min="0" max="70" oninput="calcTax()"></div>
          <div class="field"><label for="tx-cash">Current Liquid Savings ($)</label><input id="tx-cash" type="number" value="16000" min="0" oninput="calcTax()"></div>
        </div>
        <div>
          <div class="card" id="tx-summary">
            <div class="metric-box"><div class="metric-label">Monthly Tax Reserve Transfer</div><div class="metric-val" id="tx-mo" style="color:#f59e0b;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Quarterly Estimated Tax Payment</div><div class="metric-val" id="tx-qtr">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">True Spendable Monthly Net</div><div class="metric-val" id="tx-net">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Business + Personal Cash Runway</div><div class="metric-val" id="tx-runway" style="color:#38bdf8;">0.0 months</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('tx-summary', this)">Copy Tax &amp; Runway Snapshot</button>
          </div>
          {render_upsell_card(p3, "Track Taxes & 12-Month Runway Automatically in Excel")}
        </div>
      </div>
    </section>
    """
    script4 = """<script>
    function calcTax() {
      const rev = parseFloat(document.getElementById('tx-rev').value) || 0;
      const biz = parseFloat(document.getElementById('tx-biz').value) || 0;
      const pers = parseFloat(document.getElementById('tx-pers').value) || 0;
      const rate = (parseFloat(document.getElementById('tx-rate').value) || 0) / 100;
      const cash = parseFloat(document.getElementById('tx-cash').value) || 0;
      const preTax = Math.max(0, rev - biz);
      const taxMo = preTax * rate;
      const net = preTax - taxMo;
      const burn = Math.max(1, biz + pers);
      const runway = cash / burn;
      document.getElementById('tx-mo').textContent = fmtUSD(taxMo) + '/mo';
      document.getElementById('tx-qtr').textContent = fmtUSD(taxMo * 3) + '/qtr';
      document.getElementById('tx-net').textContent = fmtUSD(net) + '/mo';
      document.getElementById('tx-runway').textContent = runway.toFixed(1) + ' months';
    }
    calcTax();
    </script>"""
    pages["freelance-tax-runway-calculator"] = _tool_shell(
        "freelance-tax-runway-calculator",
        "Freelance Tax Reserve & Runway Calculator (Free) | SoloMargin",
        "Estimate your monthly and quarterly freelance tax reserve, true net income, and cash runway in seconds.",
        body4,
        script4,
        "Monthly Tax Reserve = (Gross Revenue - Deductible Business Expenses) × Tax Rate. Cash Runway = Liquid Savings / (Personal Burn + Fixed Business Burn).",
        [
            ("How much cash runway should a solo freelancer keep?", "Keep at least 3 to 6 months of minimum personal + business burn liquid so you never have to accept low-paying clients out of urgency."),
            ("Should I calculate tax reserve on gross or net revenue?", "Calculate it on pre-tax profit (gross revenue minus legitimate deductible business expenses)."),
            ("Where should I store my monthly tax reserve?", "Move it into a separate high-yield Tax Savings account every time an invoice clears."),
        ],
        [
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
            ("Late Invoice Fee Calculator", "late-fee-invoice-calculator.html"),
            ("Day Rate vs Salary Converter", "day-rate-to-salary-converter.html"),
        ],
        base_url,
    )

    # 5. Late Invoice Fee & Follow-Up Calculator
    body5 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR + EMAIL GENERATOR</span>
      <h1>Late Invoice Fee &amp; Follow-Up Calculator</h1>
      <p class="lead" style="margin-left:0;">Compute exact overdue invoice late fees and generate a ready-to-send client reminder email.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="lf-amt">Invoice Amount ($)</label><input id="lf-amt" type="number" value="2500" min="0" oninput="calcLateFee()"></div>
          <div class="field"><label for="lf-days">Days Past Due Date</label><input id="lf-days" type="number" value="18" min="0" oninput="calcLateFee()"></div>
          <div class="field"><label for="lf-grace">Grace Period (Days)</label><input id="lf-grace" type="number" value="3" min="0" oninput="calcLateFee()"></div>
          <div class="field"><label for="lf-rate">Monthly Late Fee Rate (%)</label><input id="lf-rate" type="number" value="2.0" min="0" step="0.1" oninput="calcLateFee()"></div>
          <div class="field">
            <label for="lf-tone">Follow-Up Email Tone</label>
            <select id="lf-tone" onchange="calcLateFee()">
              <option value="friendly">Friendly Reminder</option>
              <option value="firm">Firm Second Notice</option>
              <option value="final">Final Notice Before Pause</option>
            </select>
          </div>
        </div>
        <div>
          <div class="card">
            <div class="metric-box"><div class="metric-label">Accrued Late Fee</div><div class="metric-val" id="lf-fee" style="color:#f59e0b;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Updated Total Due</div><div class="metric-val" id="lf-total">$0.00</div></div>
            <label style="font-size:0.9rem; font-weight:600; display:block; margin-bottom:8px;">Ready-to-Send Email</label>
            <div id="lf-email" class="code-box"></div>
            <div class="btn-row">
              <button class="btn btn-primary" type="button" onclick="copyTextById('lf-email', this)">Copy Follow-Up Email</button>
            </div>
          </div>
          {render_upsell_card(p1, "Upgrade Your Entire Pricing & Billing System")}
        </div>
      </div>
    </section>
    """
    script5 = """<script>
    function calcLateFee() {
      const amt = parseFloat(document.getElementById('lf-amt').value) || 0;
      const days = parseFloat(document.getElementById('lf-days').value) || 0;
      const grace = parseFloat(document.getElementById('lf-grace').value) || 0;
      const rate = (parseFloat(document.getElementById('lf-rate').value) || 0) / 100;
      const tone = document.getElementById('lf-tone').value;
      const chargeableDays = Math.max(0, days - grace);
      const fee = amt * rate * (chargeableDays / 30);
      const total = amt + fee;
      document.getElementById('lf-fee').textContent = fmtUSD(fee);
      document.getElementById('lf-total').textContent = fmtUSD(total);

      let msg = "";
      if (tone === "friendly") {
        msg = "Subject: Quick reminder — Invoice (" + fmtUSD(amt) + ")\\n\\nHi [Client Name],\\n\\nHope your week is going well! Just flagging that invoice for " + fmtUSD(amt) + " is now " + days + " days past due.\\n\\nCould you confirm when payment is scheduled? Let me know if you need me to resend the link.\\n\\nBest,\\n[Your Name]";
      } else if (tone === "firm") {
        msg = "Subject: Overdue Invoice Notice — Updated Balance " + fmtUSD(total) + "\\n\\nHi [Client Name],\\n\\nFollowing up on our invoice of " + fmtUSD(amt) + ", now " + days + " days overdue. Per our agreement, a late fee of " + fmtUSD(fee) + " applies, bringing the balance to " + fmtUSD(total) + ".\\n\\nPlease remit payment within 48 hours or confirm the exact transfer date.\\n\\nThanks,\\n[Your Name]";
      } else {
        msg = "Subject: FINAL NOTICE — Overdue Invoice (" + fmtUSD(total) + ")\\n\\nHi [Client Name],\\n\\nThis is a final reminder regarding the overdue balance of " + fmtUSD(total) + " (" + fmtUSD(amt) + " principal + " + fmtUSD(fee) + " late fee, " + days + " days past due).\\n\\nOngoing deliverables will pause automatically until the balance is settled in full.\\n\\nRegards,\\n[Your Name]";
      }
      document.getElementById('lf-email').textContent = msg;
    }
    calcLateFee();
    </script>"""
    pages["late-fee-invoice-calculator"] = _tool_shell(
        "late-fee-invoice-calculator",
        "Late Invoice Fee & Email Follow-Up Calculator (Free) | SoloMargin",
        "Calculate overdue invoice late fees accurately and generate polite, firm, or final reminder emails.",
        body5,
        script5,
        "Accrued Late Fee = Invoice Amount × Monthly Rate × (max(0, Days Overdue - Grace Period) / 30).",
        [
            ("What is a standard monthly late fee on freelance invoices?", "1.5% to 2.0% per month (pro-rated daily after a 3-to-5 day grace period) is widely used in B2B agreements, subject to local law."),
            ("When should I send the first follow-up email?", "Send a polite check-in 2 to 3 days past the due date—many late payments are simply missed in accounts payable."),
            ("Should I pause work if an invoice is 30+ days overdue?", "Yes. Including a clear work-pause clause in your proposal protects your cash flow and sets professional boundaries."),
        ],
        [
            ("Tax Reserve & Runway Calculator", "freelance-tax-runway-calculator.html"),
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
            ("Project Quote Calculator", "project-quote-margin-calculator.html"),
        ],
        base_url,
    )

    # 6. Consultant Day Rate to Full-Time Salary Converter
    body6 = f"""
    <section class="section">
      <span class="pill">FREE CONVERTER</span>
      <h1>Consultant Day Rate to Full-Time Salary Converter</h1>
      <p class="lead" style="margin-left:0;">Compare a freelance day rate against a full-time W-2 salary after PTO, self-employment taxes, benefits, and downtime.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="dr-day">Consultant Day Rate ($/day)</label><input id="dr-day" type="number" value="750" min="0" oninput="calcDayRate()"></div>
          <div class="field"><label for="dr-days">Billable Days per Year</label><input id="dr-days" type="number" value="200" min="1" max="260" oninput="calcDayRate()"></div>
          <div class="field"><label for="dr-benefits">Annual Health &amp; Benefits Cost ($)</label><input id="dr-benefits" type="number" value="7200" min="0" oninput="calcDayRate()"></div>
          <div class="field"><label for="dr-overhead">Annual Business Overhead ($)</label><input id="dr-overhead" type="number" value="4800" min="0" oninput="calcDayRate()"></div>
          <div class="field"><label for="dr-setax">Extra Self-Employment Tax Penalty (%)</label><input id="dr-setax" type="number" value="7.5" min="0" max="25" step="0.5" oninput="calcDayRate()"></div>
        </div>
        <div>
          <div class="card" id="dr-summary">
            <div class="metric-box"><div class="metric-label">Annual Gross Freelance Revenue</div><div class="metric-val" id="dr-gross">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Equivalent Full-Time Base Salary</div><div class="metric-val" id="dr-salary" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Effective Hourly Equivalent (8h Day)</div><div class="metric-val" id="dr-hr">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('dr-summary', this)">Copy Comparison</button>
          </div>
          {render_upsell_card(p1, "Price Day Rates & Proposals With Confidence")}
        </div>
      </div>
    </section>
    """
    script6 = """<script>
    function calcDayRate() {
      const day = parseFloat(document.getElementById('dr-day').value) || 0;
      const days = parseFloat(document.getElementById('dr-days').value) || 0;
      const ben = parseFloat(document.getElementById('dr-benefits').value) || 0;
      const over = parseFloat(document.getElementById('dr-overhead').value) || 0;
      const setax = (parseFloat(document.getElementById('dr-setax').value) || 0) / 100;
      const gross = day * days;
      const equivSalary = Math.max(0, gross * (1 - setax) - ben - over);
      document.getElementById('dr-gross').textContent = fmtUSD(gross);
      document.getElementById('dr-salary').textContent = fmtUSD(equivSalary) + '/yr';
      document.getElementById('dr-hr').textContent = fmtUSD(day / 8) + '/hr';
    }
    calcDayRate();
    </script>"""
    pages["day-rate-to-salary-converter"] = _tool_shell(
        "day-rate-to-salary-converter",
        "Consultant Day Rate to Full-Time Salary Converter (Free) | SoloMargin",
        "Convert a freelance or consultant day rate into an equivalent full-time salary accounting for PTO, benefits, overhead, and taxes.",
        body6,
        script6,
        "Equivalent Salary = (Day Rate × Billable Days) × (1 - Extra Self-Employment Tax) - Benefits Cost - Business Overhead.",
        [
            ("How many billable days per year do full-time consultants average?", "Usually 190 to 215 days per year after accounting for weekends, holidays, sick days, and unpaid gap weeks between contracts."),
            ("Why must a day rate be higher than a salaried daily rate?", "Employers pay paid time off, health insurance, employer payroll taxes, and idle bench time—as a consultant, your day rate covers all of them."),
            ("Should I quote day rates or weekly rates?", "Day rates work well for advisory workshops; weekly or project-tier quotes keep clients focused on outcomes rather than hours."),
        ],
        [
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
            ("Tax Reserve & Runway Calculator", "freelance-tax-runway-calculator.html"),
            ("Discount Break-Even Calculator", "client-discount-break-even-calculator.html"),
        ],
        base_url,
    )

    # 7. Solo Studio Utilization & Capacity Calculator
    body7 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Solo Studio Utilization &amp; Capacity Calculator</h1>
      <p class="lead" style="margin-left:0;">See how many active clients you can serve profitably without working evenings and weekends.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="ut-total">Total Working Hours per Week</label><input id="ut-total" type="number" value="40" min="1" max="90" oninput="calcUtil()"></div>
          <div class="field"><label for="ut-admin">Admin, Sales &amp; Marketing Hours / Week</label><input id="ut-admin" type="number" value="12" min="0" oninput="calcUtil()"></div>
          <div class="field"><label for="ut-client">Avg. Retainer Hours per Client / Month</label><input id="ut-client" type="number" value="20" min="1" oninput="calcUtil()"></div>
          <div class="field"><label for="ut-rate">Effective Blended Hourly Rate ($)</label><input id="ut-rate" type="number" value="95" min="1" oninput="calcUtil()"></div>
        </div>
        <div>
          <div class="card" id="ut-summary">
            <div class="metric-box"><div class="metric-label">Billable Utilization Rate</div><div class="metric-val" id="ut-pct">0%</div></div>
            <div class="metric-box"><div class="metric-label">Monthly Billable Capacity</div><div class="metric-val" id="ut-hrs" style="color:#38bdf8;">0 hrs/mo</div></div>
            <div class="metric-box"><div class="metric-label">Max Sustainable Retainer Clients</div><div class="metric-val" id="ut-clients">0</div></div>
            <div class="metric-box"><div class="metric-label">Monthly Revenue Ceiling</div><div class="metric-val" id="ut-rev" style="font-size:1.3rem;">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('ut-summary', this)">Copy Capacity Plan</button>
          </div>
          {render_upsell_card(p2, "Manage Retainer Capacity & Client Margins")}
        </div>
      </div>
    </section>
    """
    script7 = """<script>
    function calcUtil() {
      const total = Math.max(1, parseFloat(document.getElementById('ut-total').value) || 1);
      const admin = parseFloat(document.getElementById('ut-admin').value) || 0;
      const perClient = Math.max(1, parseFloat(document.getElementById('ut-client').value) || 1);
      const rate = parseFloat(document.getElementById('ut-rate').value) || 0;
      const billableWk = Math.max(0, total - admin);
      const pct = (billableWk / total) * 100;
      const moHrs = billableWk * 4.33;
      const clients = moHrs / perClient;
      const rev = moHrs * rate;
      document.getElementById('ut-pct').textContent = pct.toFixed(1) + '%';
      document.getElementById('ut-hrs').textContent = moHrs.toFixed(0) + ' hrs/mo';
      document.getElementById('ut-clients').textContent = clients.toFixed(1) + ' clients';
      document.getElementById('ut-rev').textContent = fmtUSD(rev) + '/mo';
    }
    calcUtil();
    </script>"""
    pages["agency-utilization-rate-calculator"] = _tool_shell(
        "agency-utilization-rate-calculator",
        "Solo Studio Utilization & Capacity Calculator (Free) | SoloMargin",
        "Calculate your billable utilization rate, monthly delivery capacity, max retainer clients, and revenue ceiling.",
        body7,
        script7,
        "Utilization Rate = (Total Weekly Hours - Non-Billable Admin/Sales) / Total Weekly Hours. Monthly Capacity = Billable Hours/Week × 4.33.",
        [
            ("What is a healthy utilization rate for a solo consultant?", "60% to 75% is optimal. Pushing above 85% leaves zero time for sales pipeline, learning, or unexpected scope revisions."),
            ("How do I raise my monthly revenue ceiling if capacity is maxed out?", "Either raise your blended rate, package standardized retainers, or delegate execution while retaining strategy."),
            ("Why use 4.33 weeks per month?", "52 weeks divided by 12 months equals 4.333 weeks on average, giving accurate monthly capacity."),
        ],
        [
            ("Monthly Retainer Calculator", "retainer-pricing-calculator.html"),
            ("Project Quote Calculator", "project-quote-margin-calculator.html"),
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
        ],
        base_url,
    )

    # 8. Client Discount vs Margin Break-Even Calculator
    body8 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Client Discount vs Margin Break-Even Calculator</h1>
      <p class="lead" style="margin-left:0;">See how much extra work a client discount forces you to deliver just to keep the exact same profit.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="dc-price">Standard Quote Price ($)</label><input id="dc-price" type="number" value="4000" min="1" oninput="calcDiscount()"></div>
          <div class="field"><label for="dc-margin">Current Gross Profit Margin (%)</label><input id="dc-margin" type="number" value="60" min="5" max="95" oninput="calcDiscount()"></div>
          <div class="field"><label for="dc-disc">Requested Client Discount (%)</label><input id="dc-disc" type="number" value="15" min="1" max="80" oninput="calcDiscount()"></div>
        </div>
        <div>
          <div class="card" id="dc-summary">
            <div class="metric-box"><div class="metric-label">Discounted Quote Price</div><div class="metric-val" id="dc-newprice" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">New Gross Profit Margin</div><div class="metric-val" id="dc-newmargin" style="color:#f59e0b;">0%</div></div>
            <div class="metric-box"><div class="metric-label">Profit Lost on This Deal</div><div class="metric-val" id="dc-lost">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Extra Sales Volume Needed to Break Even</div><div class="metric-val" id="dc-extra">+0%</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('dc-summary', this)">Copy Margin Impact</button>
          </div>
          {render_upsell_card(p1, "Defend Your Rates With 3-Tier Anchors")}
        </div>
      </div>
    </section>
    """
    script8 = """<script>
    function calcDiscount() {
      const price = parseFloat(document.getElementById('dc-price').value) || 0;
      const margin = (parseFloat(document.getElementById('dc-margin').value) || 0) / 100;
      const disc = (parseFloat(document.getElementById('dc-disc').value) || 0) / 100;
      const cost = price * (1 - margin);
      const newPrice = price * (1 - disc);
      const oldProfit = price - cost;
      const newProfit = newPrice - cost;
      const newMargin = newPrice > 0 ? (newProfit / newPrice) * 100 : 0;
      const lost = oldProfit - newProfit;
      const extraPct = newProfit > 0 ? ((oldProfit / newProfit) - 1) * 100 : 999;
      document.getElementById('dc-newprice').textContent = fmtUSD(newPrice);
      document.getElementById('dc-newmargin').textContent = newMargin.toFixed(1) + '%';
      document.getElementById('dc-lost').textContent = fmtUSD(lost);
      document.getElementById('dc-extra').textContent = newProfit > 0 ? '+' + extraPct.toFixed(1) + '% more volume' : 'Unprofitable!';
    }
    calcDiscount();
    </script>"""
    pages["client-discount-break-even-calculator"] = _tool_shell(
        "client-discount-break-even-calculator",
        "Client Discount vs Margin Break-Even Calculator (Free) | SoloMargin",
        "Calculate how a client discount shrinks your profit margin and how much extra volume you need to break even.",
        body8,
        script8,
        "Because your delivery cost stays fixed, 100% of any discount comes straight out of your profit. Extra Volume Required = (Original Profit / Discounted Profit) - 1.",
        [
            ("Why does a 15% discount hurt profit by way more than 15%?", "Your delivery costs don't drop when you discount—every dollar discounted comes directly out of your net profit margin."),
            ("What should I offer instead of a price discount?", "Trim scope to match their budget (Tier 1 Essentials) or ask for 100% upfront payment in exchange for a small 5% fast-pay credit."),
            ("When is a discount actually smart?", "Only when paired with a multi-month retainer commitment or reduced deliverable scope."),
        ],
        [
            ("3-Tier Project Quote Calculator", "project-quote-margin-calculator.html"),
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
            ("Monthly Retainer Calculator", "retainer-pricing-calculator.html"),
        ],
        base_url,
        upsell_product=p1,
    )

    # 9. Freelance Platform Fee Calculator (Upwork, Fiverr, PayPal & Stripe)
    body9 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Freelance Platform Fee Calculator (Upwork, Fiverr, PayPal &amp; Stripe)</h1>
      <p class="lead" style="margin-left:0;">See exact marketplace or payment fees and calculate the exact invoice amount (gross-up) so you take home 100% of your target pay.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field">
            <label for="pf-platform">Platform / Payment Processor</label>
            <select id="pf-platform" onchange="applyPlatformPreset()">
              <option value="upwork">Upwork (10% flat fee)</option>
              <option value="fiverr">Fiverr (20% seller fee)</option>
              <option value="paypal">PayPal Standard (3.49% + $0.49)</option>
              <option value="stripe">Stripe Card (2.9% + $0.30)</option>
              <option value="custom">Custom Fee (%)</option>
            </select>
          </div>
          <div class="field"><label for="pf-net">Desired Take-Home Amount ($)</label><input id="pf-net" type="number" value="1500" min="1" oninput="calcPlatformFee()"></div>
          <div class="field"><label for="pf-pct">Platform Fee Rate (%)</label><input id="pf-pct" type="number" value="10" min="0" max="50" step="0.1" oninput="calcPlatformFee()"></div>
          <div class="field"><label for="pf-fixed">Fixed Fee per Invoice ($)</label><input id="pf-fixed" type="number" value="0" min="0" step="0.01" oninput="calcPlatformFee()"></div>
        </div>
        <div>
          <div class="card" id="pf-summary">
            <div class="metric-box"><div class="metric-label">Invoice Amount to Charge (To Keep 100%)</div><div class="metric-val" id="pf-gross">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Platform Fee Paid on Gross Invoice</div><div class="metric-val" id="pf-fee" style="color:#f59e0b;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Take-Home If You Absorb Fees Instead</div><div class="metric-val" id="pf-absorbed" style="color:#38bdf8;">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('pf-summary', this)">Copy Fee Breakdown</button>
          </div>
          {render_upsell_card(p1, "Build Fees & Margin Buffers Into Every Quote")}
        </div>
      </div>
    </section>
    """
    script9 = """<script>
    function applyPlatformPreset() {
      const p = document.getElementById('pf-platform').value;
      const pctEl = document.getElementById('pf-pct');
      const fixEl = document.getElementById('pf-fixed');
      if (p === 'upwork') { pctEl.value = 10; fixEl.value = 0; }
      else if (p === 'fiverr') { pctEl.value = 20; fixEl.value = 0; }
      else if (p === 'paypal') { pctEl.value = 3.49; fixEl.value = 0.49; }
      else if (p === 'stripe') { pctEl.value = 2.9; fixEl.value = 0.30; }
      calcPlatformFee();
    }
    function calcPlatformFee() {
      const target = parseFloat(document.getElementById('pf-net').value) || 0;
      const pct = Math.min(0.80, (parseFloat(document.getElementById('pf-pct').value) || 0) / 100);
      const fixed = parseFloat(document.getElementById('pf-fixed').value) || 0;
      const gross = (target + fixed) / (1 - pct);
      const fee = gross - target;
      const absorbed = Math.max(0, target - (target * pct + fixed));
      document.getElementById('pf-gross').textContent = fmtUSD(gross);
      document.getElementById('pf-fee').textContent = fmtUSD(fee);
      document.getElementById('pf-absorbed').textContent = fmtUSD(absorbed);
    }
    calcPlatformFee();
    </script>"""
    pages["freelance-platform-fee-calculator"] = _tool_shell(
        "freelance-platform-fee-calculator",
        "Freelance Platform Fee Calculator — Upwork, Fiverr, PayPal & Stripe | SoloMargin",
        "Calculate Upwork, Fiverr, PayPal, and Stripe fees and find the exact invoice total so marketplace fees never shrink your net pay.",
        body9,
        script9,
        "Gross-Up Invoice = (Desired Net + Fixed Fee) / (1 - Platform Fee Rate). Simply adding 10% on top of $1,000 leaves you short because the platform charges 10% on the new higher total.",
        [
            ("Why doesn't adding 10% recover a 10% Upwork fee?", "Charging $1,100 minus a 10% fee ($110) leaves you with $990. Dividing by (1 - 0.10) gives $1,111.11 so you keep the full $1,000."),
            ("Should freelancers list payment fees as a separate line item?", "Usually it is cleaner to bake payment and platform overhead into your base project or hourly rate."),
            ("How much does Fiverr take on orders and tips?", "Fiverr charges sellers a flat 20% service fee across gig orders, extras, and tips."),
        ],
        [
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
            ("3-Tier Project Quote Calculator", "project-quote-margin-calculator.html"),
            ("Discount Break-Even Calculator", "client-discount-break-even-calculator.html"),
        ],
        base_url,
        upsell_product=p1,
    )

    # 10. Contractor vs Full-Time Employee Cost Calculator
    body10 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Contractor vs Full-Time Employee Cost Calculator</h1>
      <p class="lead" style="margin-left:0;">Help clients compare the true annual cost of hiring an employee (salary + benefits + payroll taxes) vs contracting you on retainer.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="ce-sal">Full-Time Base Salary ($/yr)</label><input id="ce-sal" type="number" value="95000" min="0" oninput="calcEmpVsCont()"></div>
          <div class="field"><label for="ce-load">Employer Taxes, Benefits &amp; PTO Load (%)</label><input id="ce-load" type="number" value="28" min="0" max="80" oninput="calcEmpVsCont()"></div>
          <div class="field"><label for="ce-equip">Annual Onboarding, Software &amp; Overhead ($)</label><input id="ce-equip" type="number" value="4500" min="0" oninput="calcEmpVsCont()"></div>
          <div class="field"><label for="ce-rate">Your Contractor Hourly Rate ($/hr)</label><input id="ce-rate" type="number" value="95" min="1" oninput="calcEmpVsCont()"></div>
          <div class="field"><label for="ce-hrs">Contracted Hours per Year</label><input id="ce-hrs" type="number" value="1040" min="1" oninput="calcEmpVsCont()"></div>
        </div>
        <div>
          <div class="card" id="ce-summary">
            <div class="metric-box"><div class="metric-label">True Annual Full-Time Employee Cost</div><div class="metric-val" id="ce-emp" style="color:#f59e0b;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Annual Contractor Retainer Cost</div><div class="metric-val" id="ce-cont">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Client Annual Savings With Contractor</div><div class="metric-val" id="ce-diff" style="color:#38bdf8;">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('ce-summary', this)">Copy ROI Comparison</button>
          </div>
          {render_upsell_card(p2, "Pitch Retainers Against Full-Time Hires")}
        </div>
      </div>
    </section>
    """
    script10 = """<script>
    function calcEmpVsCont() {
      const sal = parseFloat(document.getElementById('ce-sal').value) || 0;
      const load = (parseFloat(document.getElementById('ce-load').value) || 0) / 100;
      const eq = parseFloat(document.getElementById('ce-equip').value) || 0;
      const rate = parseFloat(document.getElementById('ce-rate').value) || 0;
      const hrs = parseFloat(document.getElementById('ce-hrs').value) || 0;
      const empCost = sal * (1 + load) + eq;
      const contCost = rate * hrs;
      const diff = empCost - contCost;
      document.getElementById('ce-emp').textContent = fmtUSD(empCost) + '/yr';
      document.getElementById('ce-cont').textContent = fmtUSD(contCost) + '/yr';
      document.getElementById('ce-diff').textContent = (diff >= 0 ? 'Saves ' : '+') + fmtUSD(Math.abs(diff)) + '/yr';
    }
    calcEmpVsCont();
    </script>"""
    pages["contractor-vs-employee-cost-calculator"] = _tool_shell(
        "contractor-vs-employee-cost-calculator",
        "Contractor vs Full-Time Employee Cost Calculator (Free) | SoloMargin",
        "Compare true employer cost of a full-time hire (salary, benefits, payroll taxes, overhead) versus a freelance contractor retainer.",
        body10,
        script10,
        "True Employee Cost = Base Salary × (1 + Employer Tax/Benefits Load) + Equipment & Onboarding Overhead. Contractor Cost = Hourly Rate × Contracted Hours.",
        [
            ("What is the typical employer overhead multiplier on salary?", "In North America and Europe, payroll taxes, health insurance, retirement match, and paid time off typically add 25% to 35% on top of base salary."),
            ("How can freelancers use this comparison in sales calls?", "Show CFOs and founders that a $2,000–$4,000/month retainer delivers senior expertise without $120k+ fixed payroll commitment."),
            ("When is a full-time hire cheaper than a contractor?", "Only when the company needs 1,800+ dedicated hours per year of ongoing execution."),
        ],
        [
            ("Day Rate vs Salary Converter", "day-rate-to-salary-converter.html"),
            ("Monthly Retainer Calculator", "retainer-pricing-calculator.html"),
            ("Retainer MRR Bridge Calculator", "saas-mrr-freelance-bridge-calculator.html"),
        ],
        base_url,
        upsell_product=p2,
    )

    # 11. Retainer MRR Salary-Replacement Calculator
    body11 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Retainer MRR Salary-Replacement Calculator</h1>
      <p class="lead" style="margin-left:0;">Find out exactly how many monthly retainer clients you need to cover your living burn, business tools, and taxes.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="mr-living">Target Monthly Take-Home Pay ($)</label><input id="mr-living" type="number" value="4500" min="0" oninput="calcMrrBridge()"></div>
          <div class="field"><label for="mr-biz">Monthly Business Overhead ($)</label><input id="mr-biz" type="number" value="500" min="0" oninput="calcMrrBridge()"></div>
          <div class="field"><label for="mr-tax">Effective Tax Rate (%)</label><input id="mr-tax" type="number" value="25" min="0" max="70" oninput="calcMrrBridge()"></div>
          <div class="field"><label for="mr-retainer">Average Monthly Retainer Price ($/client)</label><input id="mr-retainer" type="number" value="1800" min="1" oninput="calcMrrBridge()"></div>
        </div>
        <div>
          <div class="card" id="mr-summary">
            <div class="metric-box"><div class="metric-label">Monthly Gross MRR Target</div><div class="metric-val" id="mr-gross">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Retainer Clients Needed</div><div class="metric-val" id="mr-clients" style="color:#38bdf8;">0</div></div>
            <div class="metric-box"><div class="metric-label">Annualized Recurring Revenue</div><div class="metric-val" id="mr-arr">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('mr-summary', this)">Copy MRR Plan</button>
          </div>
          {render_upsell_card(p2, "Build Predictable Monthly Retainer Income")}
        </div>
      </div>
    </section>
    """
    script11 = """<script>
    function calcMrrBridge() {
      const liv = parseFloat(document.getElementById('mr-living').value) || 0;
      const biz = parseFloat(document.getElementById('mr-biz').value) || 0;
      const tax = Math.min(0.80, (parseFloat(document.getElementById('mr-tax').value) || 0) / 100);
      const ret = Math.max(1, parseFloat(document.getElementById('mr-retainer').value) || 1);
      const grossMrr = (liv / (1 - tax)) + biz;
      const clients = Math.ceil(grossMrr / ret);
      document.getElementById('mr-gross').textContent = fmtUSD(grossMrr) + '/mo';
      document.getElementById('mr-clients').textContent = clients + ' clients';
      document.getElementById('mr-arr').textContent = fmtUSD(grossMrr * 12) + '/yr';
    }
    calcMrrBridge();
    </script>"""
    pages["saas-mrr-freelance-bridge-calculator"] = _tool_shell(
        "saas-mrr-freelance-bridge-calculator",
        "Retainer MRR Salary-Replacement Calculator (Free) | SoloMargin",
        "Calculate the exact monthly recurring revenue and number of retainer clients required to replace your full-time paycheck.",
        body11,
        script11,
        "Gross MRR Needed = (Target Monthly Take-Home / (1 - Tax Rate)) + Business Overhead. Clients Needed = ceil(Gross MRR / Average Monthly Retainer).",
        [
            ("How many retainer clients can one freelancer safely manage?", "Most solo operators stay comfortable with 3 to 6 retainer clients—fewer than 3 creates concentration risk, and more than 6 crowds your calendar."),
            ("What if my retainers are smaller than $1,500/month?", "Either bundle extra deliverables into a $1,500–$2,500 tier or keep small maintenance clients under 5 hours/month."),
            ("Why separate tax before counting take-home pay?", "Counting gross MRR as spendable salary leads to painful tax-season shortfalls."),
        ],
        [
            ("Monthly Retainer Calculator", "retainer-pricing-calculator.html"),
            ("Studio Utilization Calculator", "agency-utilization-rate-calculator.html"),
            ("Tax Reserve & Runway Calculator", "freelance-tax-runway-calculator.html"),
        ],
        base_url,
        upsell_product=p2,
    )

    # 12. Quarterly Self-Employment Tax Safe-Harbor Estimator
    body12 = f"""
    <section class="section">
      <span class="pill">FREE CALCULATOR</span>
      <h1>Quarterly Self-Employment Tax Safe-Harbor Estimator</h1>
      <p class="lead" style="margin-left:0;">Estimate your safe-harbor quarterly tax target (100% or 110% of prior-year tax vs 90% of current-year estimate).</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="qt-prior">Prior Year Total Tax Liability ($)</label><input id="qt-prior" type="number" value="14000" min="0" oninput="calcSafeHarbor()"></div>
          <div class="field"><label for="qt-curr">Estimated Current Year Tax ($)</label><input id="qt-curr" type="number" value="18500" min="0" oninput="calcSafeHarbor()"></div>
          <div class="field">
            <label for="qt-high">Prior Year AGI Over $150,000?</label>
            <select id="qt-high" onchange="calcSafeHarbor()">
              <option value="no">No (100% Safe Harbor)</option>
              <option value="yes">Yes (110% Safe Harbor)</option>
            </select>
          </div>
          <div class="field"><label for="qt-paid">Estimated Taxes Already Paid YTD ($)</label><input id="qt-paid" type="number" value="4000" min="0" oninput="calcSafeHarbor()"></div>
        </div>
        <div>
          <div class="card" id="qt-summary">
            <div class="metric-box"><div class="metric-label">Minimum Annual Safe-Harbor Target</div><div class="metric-val" id="qt-target">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Quarterly Transfer Benchmark</div><div class="metric-val" id="qt-qtr" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Remaining Safe-Harbor Balance</div><div class="metric-val" id="qt-rem" style="color:#f59e0b;">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('qt-summary', this)">Copy Safe-Harbor Plan</button>
          </div>
          {render_upsell_card(p3, "Automate Your Monthly & Quarterly Tax Reserve")}
        </div>
      </div>
    </section>
    """
    script12 = """<script>
    function calcSafeHarbor() {
      const prior = parseFloat(document.getElementById('qt-prior').value) || 0;
      const curr = parseFloat(document.getElementById('qt-curr').value) || 0;
      const high = document.getElementById('qt-high').value === 'yes';
      const paid = parseFloat(document.getElementById('qt-paid').value) || 0;
      const priorRule = prior * (high ? 1.10 : 1.00);
      const currRule = curr * 0.90;
      const target = Math.min(priorRule, currRule);
      const rem = Math.max(0, target - paid);
      document.getElementById('qt-target').textContent = fmtUSD(target) + '/yr';
      document.getElementById('qt-qtr').textContent = fmtUSD(target / 4) + '/qtr';
      document.getElementById('qt-rem').textContent = fmtUSD(rem);
    }
    calcSafeHarbor();
    </script>"""
    pages["quarterly-estimated-tax-penalty-estimator"] = _tool_shell(
        "quarterly-estimated-tax-penalty-estimator",
        "Quarterly Self-Employment Tax Safe-Harbor Estimator (Free) | SoloMargin",
        "Estimate your annual safe-harbor tax target and quarterly self-employment tax payments to avoid underpayment penalties.",
        body12,
        script12,
        "Safe-Harbor Minimum = min(Prior-Year Tax × 100% or 110%, Current-Year Estimated Tax × 90%). Dividing by 4 gives your quarterly benchmark.",
        [
            ("What does the 100% / 110% safe-harbor rule mean?", "Paying at least 100% of last year's tax (110% if prior AGI exceeded $150k) in timely quarterly installments generally avoids underpayment penalties even if income grows."),
            ("Is this formal tax advice?", "No—use this estimator for cash budgeting and confirm exact filings with a licensed CPA in your jurisdiction."),
            ("How should I save for taxes between quarterly deadlines?", "Automate a transfer into your Tax Savings account on every invoice payment."),
        ],
        [
            ("Tax Reserve & Runway Calculator", "freelance-tax-runway-calculator.html"),
            ("Freelance Hourly Rate Calculator", "freelance-hourly-rate-calculator.html"),
            ("Day Rate vs Salary Converter", "day-rate-to-salary-converter.html"),
        ],
        base_url,
        upsell_product=p3,
    )

    return pages
