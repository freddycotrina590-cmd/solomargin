"""HTML/CSS/JS templates for SoloMargin public static website and 5 interactive tools."""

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
  background: rgba(11,17,32,0.85);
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
  padding: 10px 18px;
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
.btn-paypal { background: #0c4a6e; color: #e0f2fe; border-color: #0284c7; }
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
.pill {
  display: inline-block;
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 600;
  background: rgba(56,189,248,0.14);
  color: #7dd3fc;
}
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
.table-list th, .table-list td { text-align: left; padding: 8px; border-bottom: 1px solid rgba(148,163,184,0.15); }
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
  padding: 28px 0;
  color: var(--muted);
  font-size: 0.9rem;
}
"""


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
    channel === "crypto" ? "Cryptocurrency (USDT / BTC / ETH)" : "PayPal / Card (via Payhip or Gumroad)";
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
"""


def render_page_shell(
    title: str,
    description: str,
    root_prefix: str,
    body_html: str,
    extra_script: str = "",
) -> str:
    esc_title = html.escape(title)
    esc_desc = html.escape(description)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc_title}</title>
  <meta name="description" content="{esc_desc}" />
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
        <strong>Checkout Setup Pending (Owner Action):</strong><br/>
        This site is ready for automated sales, and the owner has not linked their live Payhip/Gumroad or Crypto checkout URL in <code>config/monetization.json</code> yet.
        Once pasted, clicking Buy opens the live PayPal or Crypto payment page automatically.
      </div>
      <div class="btn-row" style="margin-top: 16px;">
        <button class="btn btn-secondary" type="button" onclick="closeCheckoutModal()">Close</button>
      </div>
    </div>
  </div>

  <footer class="site-footer">
    <div class="container" style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px;">
      <div><strong>SoloMargin</strong> — Practical calculators &amp; Excel systems for freelancers.</div>
      <div>PayPal &amp; Crypto accepted on all Pro Kits.</div>
    </div>
  </footer>
  <script src="{root_prefix}assets/app.js"></script>
  {extra_script}
</body>
</html>
"""


def render_upsell_card(product: dict[str, Any], headline: str, root_prefix: str = "../") -> str:
    slug = html.escape(product["slug"])
    name = html.escape(product["name"])
    desc = html.escape(product["short_desc"])
    price = product["price_usd"]
    return f"""
    <div class="upsell-box">
      <span class="pill">PRO DOWNLOADABLE KIT · ${price:.0f}</span>
      <h2 style="margin: 10px 0 6px;">{html.escape(headline)}</h2>
      <p style="color: var(--muted); margin: 0 0 12px;"><strong>{name}:</strong> {desc} Instant ZIP delivery after payment.</p>
      <div class="btn-row">
        <button class="btn btn-paypal" type="button" onclick="openCheckout('{slug}', 'paypal')">Buy with PayPal (${price:.0f})</button>
        <button class="btn btn-crypto" type="button" onclick="openCheckout('{slug}', 'crypto')">Pay with Crypto (${price:.0f})</button>
        <a class="btn btn-secondary" href="{root_prefix}store/index.html">See what's inside</a>
      </div>
    </div>
    """


def render_home_page(opportunities: list[dict[str, Any]], products: list[dict[str, Any]]) -> str:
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
        product_cards.append(
            f"""
            <div class="card">
              <span class="pill">{html.escape(prod.get('badge', 'PRO KIT'))}</span>
              <h3 style="margin:10px 0 6px;">{html.escape(prod['name'])}</h3>
              <div class="price-tag">${price:.0f}</div>
              <p style="color:var(--muted); font-size:0.95rem;">{html.escape(prod['short_desc'])}</p>
              <div class="btn-row">
                <button class="btn btn-paypal" type="button" onclick="openCheckout('{slug}', 'paypal')">PayPal</button>
                <button class="btn btn-crypto" type="button" onclick="openCheckout('{slug}', 'crypto')">Crypto</button>
              </div>
            </div>
            """
        )

    body = f"""
    <section class="hero">
      <div class="hero-badge">100% Free Client-Side Calculators · Instant Pro Excel Kits</div>
      <h1>Price Your Freelance Work With Real Margin</h1>
      <p class="lead">Stop guessing hourly rates, absorbing scope creep, or forgetting quarterly taxes. Run the numbers free in seconds, or grab our ready-to-use Excel &amp; template packs.</p>
      <div class="btn-row" style="justify-content:center;">
        <a class="btn btn-primary" href="#tools">Try Free Calculators</a>
        <a class="btn btn-secondary" href="store/index.html">Browse Pro Kits ($12–$19)</a>
      </div>
    </section>

    <section id="tools" class="section">
      <h2>5 Free Financial Calculators for Freelancers</h2>
      <div class="grid grid-3">{''.join(tool_cards)}</div>
    </section>

    <section class="section">
      <h2>Pro Downloadable Systems (PayPal &amp; Crypto)</h2>
      <div class="grid grid-3">{''.join(product_cards)}</div>
    </section>

    <section class="section card">
      <h2>Learn the Exact Formulas</h2>
      <p style="color:var(--muted);">Read our step-by-step guides on pricing hourly rates, structuring retainers, and protecting your cash runway.</p>
      <a class="btn btn-secondary" href="blog/index.html">Read Freelance Finance Guides &rarr;</a>
    </section>
    """
    return render_page_shell(
        title="SoloMargin — Free Freelance Pricing Calculators & Pro Excel Kits",
        description="Free freelance hourly rate, retainer pricing, project margin, tax runway, and late invoice calculators plus downloadable Excel business kits.",
        root_prefix="",
        body_html=body,
    )


def render_store_page(products: list[dict[str, Any]], catalog_items: dict[str, dict[str, Any]]) -> str:
    cards = []
    for prod in products:
        slug = prod["slug"]
        meta = catalog_items.get(slug, {})
        files_li = "".join(f"<li><code>{html.escape(f)}</code></li>" for f in meta.get("files", []))
        price = prod["price_usd"]
        cards.append(
            f"""
            <div class="card">
              <span class="pill">{html.escape(prod.get('badge', 'PRO KIT'))}</span>
              <h2 style="margin:10px 0 4px;">{html.escape(prod['name'])}</h2>
              <div class="price-tag">${price:.0f} <span style="font-size:0.9rem;color:var(--muted);font-weight:400;">one-time · lifetime updates</span></div>
              <p style="color:var(--muted);">{html.escape(prod['short_desc'])}</p>
              <strong style="font-size:0.9rem;">Included inside <code>{html.escape(prod['zip_filename'])}</code>:</strong>
              <ul style="color:#cbd5e1; font-size:0.9rem;">{files_li}</ul>
              <div class="btn-row">
                <button class="btn btn-paypal" type="button" onclick="openCheckout('{html.escape(slug)}', 'paypal')">Buy with PayPal (${price:.0f})</button>
                <button class="btn btn-crypto" type="button" onclick="openCheckout('{html.escape(slug)}', 'crypto')">Buy with Crypto (${price:.0f})</button>
              </div>
            </div>
            """
        )

    body = f"""
    <section class="hero" style="padding-bottom:16px;">
      <div class="hero-badge">Instant Digital Download · PayPal &amp; Crypto Accepted</div>
      <h1>SoloMargin Pro Business Kits</h1>
      <p class="lead">Formula-driven Excel workbooks, client proposal templates, and email scripts built to pay for themselves on your very next client quote.</p>
    </section>
    <section class="section">
      <div class="grid grid-3">{''.join(cards)}</div>
    </section>
    """
    return render_page_shell(
        title="Pro Freelance Excel Kits & Templates | SoloMargin Store",
        description="Download formula-driven freelance pricing, retainer profit, and tax runway Excel kits. Instant checkout with PayPal or Cryptocurrency.",
        root_prefix="../",
        body_html=body,
    )


def render_tool_pages(products_by_slug: dict[str, dict[str, Any]]) -> dict[str, str]:
    """Return mapping of tool_slug -> full HTML content for all 5 calculators."""
    pages: dict[str, str] = {}

    # 1. Freelance Hourly Rate Calculator
    p1 = products_by_slug["freelance-pricing-os"]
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
    pages["freelance-hourly-rate-calculator"] = render_page_shell(
        "Freelance Hourly Rate Calculator (Free) | SoloMargin",
        "Calculate your break-even and recommended freelance hourly and day rate after taxes, business expenses, and vacation weeks.",
        "../",
        body1,
        script1,
    )

    # 2. Project Quote & Margin Calculator
    p2 = products_by_slug["retainer-profit-kit"]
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
    pages["project-quote-margin-calculator"] = render_page_shell(
        "Project Quote & Margin Calculator (Free) | SoloMargin",
        "Build 3-tier fixed-fee project quotes with scope-creep buffers and real gross margin calculations.",
        "../",
        body2,
        script2,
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
    pages["retainer-pricing-calculator"] = render_page_shell(
        "Monthly Retainer Pricing Calculator (Free) | SoloMargin",
        "Calculate recurring monthly retainer pricing, client savings, and overage billing rates.",
        "../",
        body3,
        script3,
    )

    # 4. Freelance Tax Reserve & Runway Calculator
    p3 = products_by_slug["solopreneur-tax-runway"]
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
    pages["freelance-tax-runway-calculator"] = render_page_shell(
        "Freelance Tax Reserve & Runway Calculator (Free) | SoloMargin",
        "Estimate your monthly and quarterly freelance tax reserve, true net income, and cash runway in seconds.",
        "../",
        body4,
        script4,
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
    pages["late-fee-invoice-calculator"] = render_page_shell(
        "Late Invoice Fee & Email Follow-Up Calculator (Free) | SoloMargin",
        "Calculate overdue invoice late fees accurately and generate polite, firm, or final reminder emails.",
        "../",
        body5,
        script5,
    )

    return pages
