"""Plantillas HTML/CSS/JS en español para MargenChef: 8 calculadoras gastronómicas, tienda Pro, SEO y CRO."""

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
  background: rgba(11,17,32,0.90);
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
nav.nav-links { display: flex; gap: 14px; flex-wrap: wrap; align-items: center; }
nav.nav-links a { color: var(--muted); font-weight: 500; font-size: 0.95rem; }
nav.nav-links a:hover { color: var(--text); text-decoration: none; }
.currency-select {
  background: var(--surface-2);
  color: var(--text);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 6px 10px;
  font-size: 0.88rem;
  font-weight: 600;
}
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
.hero { padding: 54px 0 34px; text-align: center; }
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
h1 { font-size: clamp(1.95rem, 4vw, 3rem); line-height: 1.15; margin: 0 0 16px; }
.lead { color: var(--muted); max-width: 740px; margin: 0 auto 28px; font-size: 1.08rem; }
.grid { display: grid; gap: 20px; }
.grid-3 { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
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
.section { padding: 34px 0; }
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
.metric-val { font-size: 1.6rem; font-weight: 800; color: #6ee7b7; }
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
footer.site-footer {
  border-top: 1px solid rgba(148,163,184,0.16);
  margin-top: 48px;
  padding: 28px 0 88px;
  color: var(--muted);
  font-size: 0.9rem;
}
"""

EXCEL_WORKBOOK_TABS = [
    ("Sistema de Costeo de Recetas PRO ($15)", "Dashboard_Rentabilidad, Base_Insumos, Escandallo_Recetas, Precios_Delivery_Apps, Ingenieria_Menu", "2 gráficos nativos, INDEX/MATCH automático, semáforo Food Cost y precios Rappi/PedidosYa/UberEats"),
    ("Kit de Rentabilidad para Repostería ($12)", "Dashboard_Pedidos, Insumos_Reposteria, Cotizador_Tortas_Postres, Agenda_Pedidos_Cobros", "1 gráfico nativo, costo por gramo con merma, mano de obra + horno, precio mayorista y saldo de anticipos"),
    ("Control Financiero Gastronómico PRO ($17)", "Dashboard_Financiero, Punto_Equilibrio, Flujo_Caja_12M, Registro_Compras", "2 gráficos nativos, alerta Prime Cost <=60%, tickets mínimos diarios y compras consolidadas con SUMIF"),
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
    catalog_json = json.dumps(catalog_map, indent=2, ensure_ascii=False)
    return f"""window.MARGENCHEF_CATALOG = {catalog_json};

function getCurrencySymbol() {{
  try {{
    return localStorage.getItem("margenchef_currency") || "$";
  }} catch (e) {{
    return "$";
  }}
}}

function setCurrencySymbol(sym) {{
  try {{
    localStorage.setItem("margenchef_currency", sym);
  }} catch (e) {{}}
  document.querySelectorAll(".currency-sym").forEach(el => (el.textContent = sym));
  if (typeof window.recalcActiveTool === "function") {{
    window.recalcActiveTool();
  }}
}}

document.addEventListener("DOMContentLoaded", () => {{
  const sym = getCurrencySymbol();
  const sel = document.getElementById("global-currency");
  if (sel) sel.value = sym;
  document.querySelectorAll(".currency-sym").forEach(el => (el.textContent = sym));
}});

function isValidExternalUrl(url) {{
  if (!url) return false;
  if (url.includes("REPLACE_WITH_YOUR_")) return false;
  return url.startsWith("https://") || url.startsWith("http://");
}}

function openCheckout(slug, channel) {{
  const product = (window.MARGENCHEF_CATALOG || {{}})[slug];
  if (!product) return;
  const targetUrl = channel === "crypto" ? product.crypto_checkout_url : product.paypal_checkout_url;
  if (isValidExternalUrl(targetUrl)) {{
    window.open(targetUrl, "_blank", "noopener,noreferrer");
    return;
  }}
  const modal = document.getElementById("checkout-modal");
  if (!modal) return;
  document.getElementById("modal-product-title").textContent = product.name + " ($" + product.price_usd + " USD)";
  document.getElementById("modal-channel-label").textContent =
    channel === "crypto" ? "Criptomonedas (USDT / BTC / ETH)" : "PayPal o Tarjeta (vía Payhip)";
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
        btnEl.textContent = "¡Copiado!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }}
    }});
  }}
}}

function copyCurrentUrl(btnEl) {{
  if (navigator.clipboard && navigator.clipboard.writeText) {{
    navigator.clipboard.writeText(window.location.href).then(() => {{
      if (btnEl) {{
        const prev = btnEl.textContent;
        btnEl.textContent = "¡Enlace copiado!";
        setTimeout(() => (btnEl.textContent = prev), 1500);
      }}
    }});
  }}
}}

function fmtMoney(num) {{
  const sym = getCurrencySymbol();
  if (!isFinite(num)) return sym + "0.00";
  return sym + num.toLocaleString("en-US", {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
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
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc_title}</title>
  <meta name="description" content="{esc_desc}" />
  {canonical_tag}
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="es_LA" />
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
      <a class="brand" href="{root_prefix}index.html"><span class="dot"></span>MargenChef</a>
      <nav class="nav-links">
        <a href="{root_prefix}index.html#herramientas">Calculadoras Gratis</a>
        <a href="{root_prefix}store/index.html">Plantillas Excel Pro</a>
        <a href="{root_prefix}blog/index.html">Guías</a>
        <select id="global-currency" class="currency-select" aria-label="Moneda" onchange="setCurrencySymbol(this.value)">
          <option value="$">$ USD</option>
          <option value="S/">S/ PEN</option>
          <option value="MX$">MX$ MXN</option>
          <option value="COP$">COP$</option>
          <option value="€">€ EUR</option>
        </select>
        <a class="btn btn-primary" href="{root_prefix}store/index.html">Ver Sistemas Excel</a>
      </nav>
    </div>
  </header>

  <main class="container">
    {body_html}
  </main>

  <div id="checkout-modal" class="modal-backdrop" onclick="if(event.target===this) closeCheckoutModal()">
    <div class="modal-card">
      <h3 id="modal-product-title">Sistema Excel Pro</h3>
      <p style="color: var(--muted); margin-top: 0;">Método elegido: <strong id="modal-channel-label">PayPal</strong></p>
      <div class="notice">
        Usa el botón de compra con PayPal o Tarjeta en la tarjeta del producto para completar la descarga instantánea.
      </div>
      <div class="btn-row" style="margin-top: 16px;">
        <button class="btn btn-secondary" type="button" onclick="closeCheckoutModal()">Cerrar</button>
      </div>
    </div>
  </div>

  <footer class="site-footer">
    <div class="container" style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px;">
      <div><strong>MargenChef</strong> — Calculadoras gratuitas y sistemas Excel para restaurantes, delivery y repostería.</div>
      <div>Descarga ZIP inmediata · Pago seguro con PayPal o Tarjeta</div>
    </div>
  </footer>
  <script src="{root_prefix}assets/app.js"></script>
  {extra_script}
</body>
</html>
"""


def render_checkout_buttons(product: dict[str, Any], extra_link_html: str = "") -> str:
    """Botones CRO limpios en español: muestra Cripto solo cuando tiene enlace real configurado."""
    slug = html.escape(product["slug"])
    price = product["price_usd"]
    paypal_url = product.get("paypal_checkout_url", "")
    crypto_url = product.get("crypto_checkout_url", "")

    buttons: list[str] = []
    if _is_valid_external_url(paypal_url):
        buttons.append(
            f'<button class="btn btn-paypal" type="button" onclick="openCheckout(\'{slug}\', \'paypal\')">Comprar ahora — PayPal o Tarjeta (${price:.0f} USD)</button>'
        )
    if _is_valid_external_url(crypto_url):
        buttons.append(
            f'<button class="btn btn-crypto" type="button" onclick="openCheckout(\'{slug}\', \'crypto\')">Pagar con Cripto (${price:.0f} USD)</button>'
        )
    if not buttons:
        buttons.append(
            f'<button class="btn btn-paypal" type="button" onclick="openCheckout(\'{slug}\', \'paypal\')">Comprar ahora (${price:.0f} USD)</button>'
        )
    if extra_link_html:
        buttons.append(extra_link_html)

    return (
        f'<div class="btn-row">{"".join(buttons)}</div>'
        '<div class="trust-note">Descarga ZIP inmediata · Compatible con Excel y Google Sheets · Pago seguro PayPal y Tarjeta</div>'
    )


def render_upsell_card(product: dict[str, Any], headline: str, root_prefix: str = "../") -> str:
    name = html.escape(product["name"])
    desc = html.escape(product["short_desc"])
    price = product["price_usd"]
    btns = render_checkout_buttons(
        product,
        extra_link_html=f'<a class="btn btn-secondary" href="{root_prefix}store/index.html">Ver qué incluye</a>',
    )
    return f"""
    <div class="upsell-box">
      <span class="pill">SISTEMA EXCEL PRO · ${price:.0f} USD</span>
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
        <h2>Cómo funciona la fórmula y preguntas frecuentes</h2>
        <p style="color:#cbd5e1;">{html.escape(formula_text)}</p>
        {faq_html}
        <div style="margin-top:20px;">
          <strong style="font-size:0.9rem; color:var(--muted);">Otras calculadoras gratuitas:</strong>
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
              <span class="pill">CALCULADORA GRATIS</span>
              <h3 style="margin:10px 0 8px;">{html.escape(opp['title'])}</h3>
              <p style="color:var(--muted); font-size:0.95rem;">{html.escape(opp['conversion_angle'])}</p>
              <a class="btn btn-secondary" href="tools/{html.escape(opp['tool_slug'])}.html">Abrir calculadora &rarr;</a>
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
              <img class="cover-img" src="assets/covers/{slug}-cover.png" alt="Portada {html.escape(prod['name'])}" width="1200" height="800" loading="lazy" />
              <span class="pill">{html.escape(prod.get('badge', 'KIT PRO'))}</span>
              <h3 style="margin:10px 0 6px;">{html.escape(prod['name'])}</h3>
              <div class="price-tag">${price:.0f} <span style="font-size:0.9rem;color:var(--muted);font-weight:400;">USD</span></div>
              <p style="color:var(--muted); font-size:0.95rem;">{html.escape(prod['short_desc'])}</p>
              {btns}
            </div>
            """
        )

    body = f"""
    <section class="hero">
      <div class="hero-badge">8 Calculadoras Gratis en Español · Sistemas Excel Pro con Gráficos</div>
      <h1>Costea tus Recetas, Delivery y Repostería Sin Perder Dinero</h1>
      <p class="lead">Deja de calcular tus precios a ojo o regalar tu margen a Rappi, PedidosYa y Uber Eats. Usa nuestras 8 calculadoras gratuitas o descarga nuestros sistemas Excel listos para usar.</p>
      <div class="btn-row" style="justify-content:center;">
        <a class="btn btn-primary" href="#herramientas">Probar 8 Calculadoras Gratis</a>
        <a class="btn btn-secondary" href="store/index.html">Ver Sistemas Excel Pro ($12–$17 USD)</a>
      </div>
    </section>

    <section id="herramientas" class="section">
      <h2>8 Calculadoras Gratuitas para Negocios Gastronómicos</h2>
      <div class="grid grid-3">{''.join(tool_cards)}</div>
    </section>

    <section class="section">
      <h2>Sistemas Excel Pro Descargables (Con Gráficos y Fórmulas)</h2>
      <div class="grid grid-3">{''.join(product_cards)}</div>
    </section>

    <section class="section card">
      <h2>Guías Prácticas de Costeo y Rentabilidad</h2>
      <p style="color:var(--muted);">Aprende paso a paso a calcular escandallos con merma, fijar precios en apps de delivery, cotizar tortas y controlar tu Prime Cost.</p>
      <a class="btn btn-secondary" href="blog/index.html">Leer Guías de MargenChef &rarr;</a>
    </section>
    """
    canonical = f"{base_url}/" if base_url else ""
    og_img = f"{base_url}/assets/og-cover.png" if base_url else ""
    return render_page_shell(
        title="MargenChef — Calculadoras Gratis de Costeo de Recetas, Delivery y Repostería",
        description="Calculadoras gratis de escandallo y costo de recetas, comisiones Rappi/PedidosYa/Uber Eats, precios de repostería, merma y punto de equilibrio para restaurantes.",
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
              <img class="cover-img" src="../assets/covers/{html.escape(slug)}-cover.png" alt="Portada {html.escape(prod['name'])}" width="1200" height="800" loading="lazy" />
              <span class="pill">{html.escape(prod.get('badge', 'KIT PRO'))}</span>
              <h2 style="margin:10px 0 4px;">{html.escape(prod['name'])}</h2>
              <div class="price-tag">${price:.0f} <span style="font-size:0.9rem;color:var(--muted);font-weight:400;">USD · pago único de por vida</span></div>
              <p style="color:var(--muted);">{html.escape(prod['short_desc'])}</p>
              <strong style="font-size:0.9rem;">Contenido incluido en <code>{html.escape(prod['zip_filename'])}</code>:</strong>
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
      <div class="hero-badge">Descarga Inmediata · Excel (.xlsx) con Gráficos Nativos y Sin Macros</div>
      <h1>Sistemas Excel Pro de MargenChef</h1>
      <p class="lead">Hojas profesionales listas para restaurantes, dark kitchens, cafeterías y reposterías. Solo llenas las celdas azules y los gráficos, semáforos y precios de delivery se calculan solos.</p>
    </section>
    <section class="section">
      <div class="grid grid-3">{''.join(cards)}</div>
    </section>
    <section class="section">
      <div class="card">
        <h2>Qué hay dentro de cada libro Excel</h2>
        <p style="color:var(--muted);">Todos los archivos funcionan en Microsoft Excel y Google Sheets sin macros ni instalaciones raras.</p>
        <table class="table-list">
          <thead><tr><th>Sistema Pro</th><th>Pestañas Conectadas</th><th>Automatización Incluida</th></tr></thead>
          <tbody>{tab_rows}</tbody>
        </table>
        <h3 style="margin-top:22px;">Vista previa real de fórmulas (Azul = Editable, Verde = Automático)</h3>
        <table class="excel-preview">
          <thead><tr><th>Celda</th><th>Concepto / Escandallo</th><th>Valor / Fórmula Real</th></tr></thead>
          <tbody>
            <tr><td>Base_Insumos!G4</td><td>Costo real por gramo neto con 12% merma</td><td class="excel-cell-out">=IFERROR(C4/(D4*(1-F4)),0)</td></tr>
            <tr><td>Escandallo_Recetas!E4</td><td>Costo automático desde Base_Insumos</td><td class="excel-cell-out">=IFERROR(INDEX(Base_Insumos!$G$4:$G$21,MATCH(B4,...))*C4+D4,0)</td></tr>
            <tr><td>Precios_Delivery_Apps!D9</td><td>Precio mínimo en Rappi sin perder utilidad</td><td class="excel-cell-out">=IFERROR((Costo+Utilidad+Empaque)/(1-(Comision*(1+IVA))),0)</td></tr>
          </tbody>
        </table>
      </div>
    </section>
    <section class="section">
      <div class="card">
        <h2>Calculadora Web Gratis vs. Sistema Excel Pro</h2>
        <table class="table-list">
          <thead><tr><th>Característica</th><th>Calculadoras Web Gratis</th><th>Sistemas Excel Pro ($12–$17)</th></tr></thead>
          <tbody>
            <tr><td>Cálculo rápido de 1 receta o plato</td><td>Incluido</td><td>Incluido</td></tr>
            <tr><td>Catálogo maestro de insumos con merma y recetas vinculadas</td><td style="color:var(--muted);">No guarda historial</td><td style="color:#6ee7b7;">Todo conectado automáticamente</td></tr>
            <tr><td>Gráficos nativos, semáforos de alerta y flujo de 12 meses</td><td style="color:var(--muted);">—</td><td style="color:#6ee7b7;">Incluido + plantillas PDF/MD</td></tr>
          </tbody>
        </table>
      </div>
    </section>
    """
    canonical = f"{base_url}/store/index.html" if base_url else ""
    og_img = f"{base_url}/assets/og-cover.png" if base_url else ""
    return render_page_shell(
        title="Plantillas Excel Pro para Restaurantes, Delivery y Repostería | MargenChef",
        description="Descarga sistemas Excel con gráficos y fórmulas reales para costeo de recetas, precios en Rappi/PedidosYa/Uber Eats, repostería y control financiero.",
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
    upsell_product: dict[str, Any],
) -> str:
    faq_section, faq_schema = render_faq_and_links(formula_text, faqs, related)
    p_slug = html.escape(upsell_product["slug"])
    p_name = html.escape(upsell_product["name"])
    p_price = upsell_product["price_usd"]
    sticky_html = f"""
    <div id="sticky-cta" class="sticky-cta">
      <div style="font-size:0.9rem;">
        <strong>Lleva esto a Excel automático:</strong> {p_name} (${p_price:.0f} USD)
      </div>
      <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
        <button class="btn btn-secondary" style="padding:7px 12px; font-size:0.85rem;" type="button" onclick="copyCurrentUrl(this)">Compartir calculadora</button>
        <button class="btn btn-primary" style="padding:7px 14px; font-size:0.85rem;" type="button" onclick="openCheckout('{p_slug}', 'paypal')">Descargar Excel (${p_price:.0f})</button>
        <button class="sticky-close" type="button" aria-label="Cerrar" onclick="document.getElementById('sticky-cta').style.display='none'">&times;</button>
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
        "inLanguage": "es",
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
    """Devuelve el mapa tool_slug -> HTML completo para las 8 calculadoras de MargenChef."""
    pages: dict[str, str] = {}
    p_rec = products_by_slug["sistema-costeo-recetas-pro"]
    p_rep = products_by_slug["kit-rentabilidad-reposteria"]
    p_fin = products_by_slug["control-financiero-restaurante"]

    # 1. Calculadora de Costo de Receta y Precio de Venta
    body1 = f"""
    <section class="section">
      <span class="pill">CALCULADORA GRATIS</span>
      <h1>Calculadora de Costo de Receta y Precio de Venta</h1>
      <p class="lead" style="margin-left:0;">Ingresa el costo de tus ingredientes, merma promedio, empaque y margen objetivo para saber exactamente cuánto cobrar por porción.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="rc-ing">Costo Total de Ingredientes de la Receta (<span class="currency-sym">$</span>)</label><input id="rc-ing" type="number" value="18.50" min="0" step="0.1" oninput="calcReceta()"></div>
          <div class="field"><label for="rc-merma">Merma y Desperdicio Promedio (%)</label><input id="rc-merma" type="number" value="10" min="0" max="60" oninput="calcReceta()"></div>
          <div class="field"><label for="rc-emp">Empaque / Guarnición por Porción (<span class="currency-sym">$</span>)</label><input id="rc-emp" type="number" value="0.65" min="0" step="0.05" oninput="calcReceta()"></div>
          <div class="field"><label for="rc-porc">Porciones que Rinde la Receta</label><input id="rc-porc" type="number" value="6" min="1" oninput="calcReceta()"></div>
          <div class="field"><label for="rc-fc">Food Cost Objetivo (%) (Recomendado: 28%–32%)</label><input id="rc-fc" type="number" value="30" min="10" max="80" oninput="calcReceta()"></div>
        </div>
        <div>
          <div class="card" id="rc-summary">
            <div class="metric-box"><div class="metric-label">Costo Real por Porción (con merma y empaque)</div><div class="metric-val" id="rc-cost" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Precio de Venta Sugerido en Salón</div><div class="metric-val" id="rc-pvp">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Utilidad Bruta por Plato</div><div class="metric-val" id="rc-util">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Diagnóstico de Rentabilidad</div><div class="metric-val" id="rc-diag" style="font-size:1.2rem;">—</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('rc-summary', this)">Copiar Escandallo</button>
          </div>
          {render_upsell_card(p_rec, "Costea Todas tus Recetas Automáticamente en Excel")}
        </div>
      </div>
    </section>
    """
    script1 = """<script>
    function calcReceta() {
      const ing = parseFloat(document.getElementById('rc-ing').value) || 0;
      const merma = Math.min(0.85, (parseFloat(document.getElementById('rc-merma').value) || 0) / 100);
      const emp = parseFloat(document.getElementById('rc-emp').value) || 0;
      const porc = Math.max(1, parseFloat(document.getElementById('rc-porc').value) || 1);
      const fc = Math.max(0.05, Math.min(0.95, (parseFloat(document.getElementById('rc-fc').value) || 30) / 100));
      const realIng = ing / (1 - merma);
      const costPorc = (realIng / porc) + emp;
      const pvp = costPorc / fc;
      const util = pvp - costPorc;
      document.getElementById('rc-cost').textContent = fmtMoney(costPorc);
      document.getElementById('rc-pvp').textContent = fmtMoney(pvp);
      document.getElementById('rc-util').textContent = fmtMoney(util);
      const diag = fc <= 0.30 ? 'RENTABLE (<= 30% Food Cost)' : (fc <= 0.35 ? 'ACEPTABLE (31% - 35%)' : 'MARGEN AJUSTADO (> 35%)');
      document.getElementById('rc-diag').textContent = diag;
    }
    window.recalcActiveTool = calcReceta;
    calcReceta();
    </script>"""
    pages["calculadora-costo-receta-precio-venta"] = _tool_shell(
        "calculadora-costo-receta-precio-venta",
        "Calculadora de Costo de Receta y Precio de Venta Gratis | MargenChef",
        "Calcula gratis el costo por porción con merma, el porcentaje de Food Cost y el precio ideal de venta de tus recetas y platos.",
        body1,
        script1,
        "Costo Real por Porción = ((Costo Ingredientes / (1 - Merma %)) / Porciones) + Empaque. Precio Sugerido = Costo por Porción / Food Cost Objetivo.",
        [
            ("¿Cuál es el porcentaje de Food Cost ideal en un restaurante?", "Entre 28% y 32% para platos fuertes, y entre 18% y 24% para bebidas, café y pastas, dejando margen suficiente para nómina, alquiler y utilidad."),
            ("¿Por qué dividir entre (1 - Merma) en lugar de sumar el porcentaje?", "Porque la merma reduce el peso útil que compraste: si pierdes 20% al limpiar un corte, pagas 100% del precio por solo el 80% aprovechable."),
            ("¿Este precio ya sirve para vender en Rappi o PedidosYa?", "No. Este es tu precio en salón; para apps de delivery debes usar nuestra calculadora de comisiones para no perder tu utilidad."),
        ],
        [
            ("Precios Rappi / PedidosYa / Uber Eats", "calculadora-comisiones-rappi-pedidosya-ubereats.html"),
            ("Calculadora de Merma", "calculadora-merma-rendimiento-alimentos.html"),
            ("Ingeniería de Menú", "calculadora-rentabilidad-menu-platos.html"),
        ],
        base_url,
        p_rec,
    )

    # 2. Calculadora de Comisiones Rappi, PedidosYa y Uber Eats
    body2 = f"""
    <section class="section">
      <span class="pill">CALCULADORA DELIVERY</span>
      <h1>Calculadora de Precios para Rappi, PedidosYa y Uber Eats</h1>
      <p class="lead" style="margin-left:0;">Descubre cuánto te quita realmente la app y a qué precio debes publicar cada plato para ganar exactamente lo mismo que en tu local.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field">
            <label for="dl-app">App de Delivery</label>
            <select id="dl-app" onchange="presetApp()">
              <option value="rappi">Rappi (28% comisión base)</option>
              <option value="pedidosya">PedidosYa (27% comisión base)</option>
              <option value="ubereats">Uber Eats (30% comisión base)</option>
              <option value="propio">Delivery propio / WhatsApp (0%)</option>
            </select>
          </div>
          <div class="field"><label for="dl-pvp">Precio Actual en Salón (<span class="currency-sym">$</span>)</label><input id="dl-pvp" type="number" value="12.00" min="0" step="0.1" oninput="calcDelivery()"></div>
          <div class="field"><label for="dl-cost">Costo del Plato + Insumos (<span class="currency-sym">$</span>)</label><input id="dl-cost" type="number" value="3.60" min="0" step="0.1" oninput="calcDelivery()"></div>
          <div class="field"><label for="dl-emp">Empaque Extra Delivery (<span class="currency-sym">$</span>)</label><input id="dl-emp" type="number" value="0.55" min="0" step="0.05" oninput="calcDelivery()"></div>
          <div class="field"><label for="dl-com">Comisión de la App (%)</label><input id="dl-com" type="number" value="28" min="0" max="60" step="0.5" oninput="calcDelivery()"></div>
          <div class="field"><label for="dl-iva">Impuesto / IGV / IVA sobre la Comisión (%)</label><input id="dl-iva" type="number" value="18" min="0" max="30" step="0.5" oninput="calcDelivery()"></div>
        </div>
        <div>
          <div class="card" id="dl-summary">
            <div class="metric-box"><div class="metric-label">Precio Exacto en la App (Para Mantener tu Utilidad)</div><div class="metric-val" id="dl-newpvp">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Utilidad que Buscas Proteger</div><div class="metric-val" id="dl-obj" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Lo que Ganas Hoy Si Cobras Igual que en Salón</div><div class="metric-val" id="dl-hoy" style="color:#f59e0b;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Subida Necesaria vs Precio Salón</div><div class="metric-val" id="dl-pct" style="font-size:1.3rem;">+0%</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('dl-summary', this)">Copiar Cálculo Delivery</button>
          </div>
          {render_upsell_card(p_rec, "Calcula Automáticamente Todo tu Menú en Rappi, PedidosYa y Uber Eats")}
        </div>
      </div>
    </section>
    """
    script2 = """<script>
    function presetApp() {
      const a = document.getElementById('dl-app').value;
      const c = document.getElementById('dl-com');
      if (a === 'rappi') c.value = 28;
      else if (a === 'pedidosya') c.value = 27;
      else if (a === 'ubereats') c.value = 30;
      else c.value = 0;
      calcDelivery();
    }
    function calcDelivery() {
      const pvp = parseFloat(document.getElementById('dl-pvp').value) || 0;
      const cost = parseFloat(document.getElementById('dl-cost').value) || 0;
      const emp = parseFloat(document.getElementById('dl-emp').value) || 0;
      const com = (parseFloat(document.getElementById('dl-com').value) || 0) / 100;
      const iva = (parseFloat(document.getElementById('dl-iva').value) || 0) / 100;
      const realCom = Math.min(0.85, com * (1 + iva));
      const targetUtil = pvp - cost;
      const appPrice = (cost + targetUtil + emp) / (1 - realCom);
      const utilHoy = pvp * (1 - realCom) - cost - emp;
      const pct = pvp > 0 ? ((appPrice - pvp) / pvp) * 100 : 0;
      document.getElementById('dl-newpvp').textContent = fmtMoney(appPrice);
      document.getElementById('dl-obj').textContent = fmtMoney(targetUtil);
      document.getElementById('dl-hoy').textContent = fmtMoney(utilHoy);
      document.getElementById('dl-pct').textContent = '+' + pct.toFixed(1) + '%';
    }
    window.recalcActiveTool = calcDelivery;
    calcDelivery();
    </script>"""
    pages["calculadora-comisiones-rappi-pedidosya-ubereats"] = _tool_shell(
        "calculadora-comisiones-rappi-pedidosya-ubereats",
        "Calculadora de Precios Rappi, PedidosYa y Uber Eats | MargenChef",
        "Calcula a qué precio vender tus platos en Rappi, PedidosYa o Uber Eats considerando comisión, IVA/IGV y empaque sin perder margen.",
        body2,
        script2,
        "Comisión Efectiva = Comisión % × (1 + IVA/IGV). Precio App = (Costo Plato + Utilidad Salón + Empaque) / (1 - Comisión Efectiva).",
        [
            ("¿Por qué no basta con subir 28% al precio de salón si la app cobra 28%?", "Porque la app cobra el 28% sobre el precio final ya subido (y además suma IVA/IGV sobre esa comisión). Sin usar la fórmula gross-up pierdes dinero en cada pedido."),
            ("¿Debo incluir el costo del envase descartable en delivery?", "Sí. Los envases térmicos, bolsas y cubiertos suelen costar entre 4% y 8% del pedido y erosionan rápido tu utilidad."),
            ("¿Qué pasa si la app exige paridad de precios?", "Crea combos exclusivos de delivery (plato + bebida o porción doble) donde puedas fijar el precio rentable desde cero."),
        ],
        [
            ("Costo de Receta y Precio de Venta", "calculadora-costo-receta-precio-venta.html"),
            ("Margen de Bebidas y Café", "calculadora-margen-ganancia-bebidas-cafe.html"),
            ("Punto de Equilibrio Restaurante", "calculadora-punto-equilibrio-restaurante.html"),
        ],
        base_url,
        p_rec,
    )

    # 3. Calculadora de Merma y Rendimiento en Cocina
    body3 = f"""
    <section class="section">
      <span class="pill">CALCULADORA GRATIS</span>
      <h1>Calculadora de Merma y Rendimiento en Cocina</h1>
      <p class="lead" style="margin-left:0;">Calcula el porcentaje real de desperdicio al limpiar carnes, pescados, verduras o frutas y el verdadero costo por kilo útil.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="mr-bruto">Peso Bruto Comprado (kg o g)</label><input id="mr-bruto" type="number" value="10" min="0.01" step="0.1" oninput="calcMerma()"></div>
          <div class="field"><label for="mr-neto">Peso Neto Limpio Aprovechable (misma unidad)</label><input id="mr-neto" type="number" value="7.8" min="0.01" step="0.1" oninput="calcMerma()"></div>
          <div class="field"><label for="mr-precio">Precio Pagado por Kilo/Unidad Bruto (<span class="currency-sym">$</span>)</label><input id="mr-precio" type="number" value="11.50" min="0" step="0.1" oninput="calcMerma()"></div>
        </div>
        <div>
          <div class="card" id="mr-summary">
            <div class="metric-box"><div class="metric-label">Porcentaje de Rendimiento Útil</div><div class="metric-val" id="mr-rend">0%</div></div>
            <div class="metric-box"><div class="metric-label">Porcentaje de Merma</div><div class="metric-val" id="mr-pct" style="color:#f59e0b;">0%</div></div>
            <div class="metric-box"><div class="metric-label">Costo Real por Kilo/Unidad Limpia</div><div class="metric-val" id="mr-real" style="color:#38bdf8;">$0.00</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('mr-summary', this)">Copiar Rendimiento</button>
          </div>
          {render_upsell_card(p_rec, "Guarda Toda tu Base de Insumos con Merma Automática")}
        </div>
      </div>
    </section>
    """
    script3 = """<script>
    function calcMerma() {
      const bruto = Math.max(0.001, parseFloat(document.getElementById('mr-bruto').value) || 1);
      const neto = Math.min(bruto, Math.max(0.001, parseFloat(document.getElementById('mr-neto').value) || 0));
      const precio = parseFloat(document.getElementById('mr-precio').value) || 0;
      const rend = (neto / bruto) * 100;
      const merma = 100 - rend;
      const costoReal = precio / (neto / bruto);
      document.getElementById('mr-rend').textContent = rend.toFixed(1) + '%';
      document.getElementById('mr-pct').textContent = merma.toFixed(1) + '%';
      document.getElementById('mr-real').textContent = fmtMoney(costoReal);
    }
    window.recalcActiveTool = calcMerma;
    calcMerma();
    </script>"""
    pages["calculadora-merma-rendimiento-alimentos"] = _tool_shell(
        "calculadora-merma-rendimiento-alimentos",
        "Calculadora de Merma y Rendimiento de Alimentos | MargenChef",
        "Calcula gratis el rendimiento, porcentaje de merma y costo real por kilo limpio de carnes, pescados, frutas y vegetales.",
        body3,
        script3,
        "Rendimiento (%) = (Peso Neto Limpio / Peso Bruto) × 100. Costo Real Limpio = Precio de Compra / (Rendimiento %).",
        [
            ("¿Cuál es la merma promedio de proteínas y vegetales?", "Pollo y lomo limpio suelen perder entre 12% y 20%; salmón entero 18%–25%; papas y paltas entre 20% y 30%."),
            ("¿Cada cuánto conviene medir la merma en cocina?", "Cada vez que cambies de proveedor o cortes un producto nuevo de alto costo."),
            ("¿La merma aprovechable (huesos para fondos) reduce el costo?", "Si realmente la usas para caldos que reemplazan compras externas, puedes asignarle un valor de recuperación; si va a basura, es merma 100%."),
        ],
        [
            ("Costo de Receta y Precio de Venta", "calculadora-costo-receta-precio-venta.html"),
            ("Ingeniería de Menú", "calculadora-rentabilidad-menu-platos.html"),
            ("Prime Cost Restaurante", "calculadora-prime-cost-restaurante.html"),
        ],
        base_url,
        p_rec,
    )

    # 4. Calculadora de Punto de Equilibrio para Restaurantes
    body4 = f"""
    <section class="section">
      <span class="pill">CALCULADORA FINANCIERA</span>
      <h1>Calculadora de Punto de Equilibrio para Restaurantes</h1>
      <p class="lead" style="margin-left:0;">Calcula exactamente cuánto debes vender al mes y cuántos clientes diarios necesitas para cubrir todos tus gastos fijos.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="pe-alq">Alquiler + Servicios Fijos Mensuales (<span class="currency-sym">$</span>)</label><input id="pe-alq" type="number" value="2300" min="0" oninput="calcPE()"></div>
          <div class="field"><label for="pe-nom">Nómina Fija Mensual (<span class="currency-sym">$</span>)</label><input id="pe-nom" type="number" value="3600" min="0" oninput="calcPE()"></div>
          <div class="field"><label for="pe-otr">Otros Fijos (Software, Contabilidad, Publicidad) (<span class="currency-sym">$</span>)</label><input id="pe-otr" type="number" value="400" min="0" oninput="calcPE()"></div>
          <div class="field"><label for="pe-fc">Costo Variable Promedio (Food Cost + Empaque %)</label><input id="pe-fc" type="number" value="32" min="5" max="85" oninput="calcPE()"></div>
          <div class="field"><label for="pe-dias">Días que Abres al Mes</label><input id="pe-dias" type="number" value="26" min="1" max="31" oninput="calcPE()"></div>
          <div class="field"><label for="pe-tick">Ticket Promedio por Cliente (<span class="currency-sym">$</span>)</label><input id="pe-tick" type="number" value="14.50" min="1" step="0.5" oninput="calcPE()"></div>
        </div>
        <div>
          <div class="card" id="pe-summary">
            <div class="metric-box"><div class="metric-label">Venta Mínima Mensual (Punto de Equilibrio)</div><div class="metric-val" id="pe-mes">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Meta Mínima de Venta Diaria</div><div class="metric-val" id="pe-dia" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Clientes / Pedidos Mínimos por Día</div><div class="metric-val" id="pe-cli" style="color:#f59e0b;">0</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('pe-summary', this)">Copiar Meta Diaria</button>
          </div>
          {render_upsell_card(p_fin, "Controla tu Punto de Equilibrio y Flujo de Caja 12 Meses en Excel")}
        </div>
      </div>
    </section>
    """
    script4 = """<script>
    function calcPE() {
      const fijos = (parseFloat(document.getElementById('pe-alq').value) || 0)
                  + (parseFloat(document.getElementById('pe-nom').value) || 0)
                  + (parseFloat(document.getElementById('pe-otr').value) || 0);
      const fc = Math.min(0.90, (parseFloat(document.getElementById('pe-fc').value) || 0) / 100);
      const dias = Math.max(1, parseFloat(document.getElementById('pe-dias').value) || 1);
      const tick = Math.max(0.5, parseFloat(document.getElementById('pe-tick').value) || 1);
      const contrib = Math.max(0.05, 1 - fc);
      const vMes = fijos / contrib;
      const vDia = vMes / dias;
      const cli = vDia / tick;
      document.getElementById('pe-mes').textContent = fmtMoney(vMes) + '/mes';
      document.getElementById('pe-dia').textContent = fmtMoney(vDia) + '/día';
      document.getElementById('pe-cli').textContent = Math.ceil(cli) + ' pedidos/día';
    }
    window.recalcActiveTool = calcPE;
    calcPE();
    </script>"""
    pages["calculadora-punto-equilibrio-restaurante"] = _tool_shell(
        "calculadora-punto-equilibrio-restaurante",
        "Calculadora de Punto de Equilibrio para Restaurantes | MargenChef",
        "Calcula cuántas ventas mensuales y pedidos diarios necesita tu restaurante, cafetería o dark kitchen para no perder dinero.",
        body4,
        script4,
        "Punto de Equilibrio Mensual = Total Costos Fijos / (1 - Costo Variable %). Venta Diaria = Equilibrio Mensual / Días Abiertos.",
        [
            ("¿Qué pasa si vendo por debajo del punto de equilibrio?", "Cada día debajo de esa cifra consume tu capital de trabajo o te obliga a endeudarte con proveedores."),
            ("¿Cómo bajo mi punto de equilibrio rápido?", "Subiendo el ticket promedio con combos/postres (mejora margen de contribución) o renegociando costos fijos."),
            ("¿Sirve también para una dark kitchen desde casa?", "Sí. Solo coloca tus costos fijos reales (alquiler proporcional, internet, gas/luz fija y sueldos)."),
        ],
        [
            ("Calculadora Prime Cost", "calculadora-prime-cost-restaurante.html"),
            ("Precios Rappi / PedidosYa", "calculadora-comisiones-rappi-pedidosya-ubereats.html"),
            ("Ingeniería de Menú", "calculadora-rentabilidad-menu-platos.html"),
        ],
        base_url,
        p_fin,
    )

    # 5. Calculadora de Precios para Tortas y Repostería (+ Cotizador WhatsApp)
    body5 = f"""
    <section class="section">
      <span class="pill">CALCULADORA REPOSTERÍA + WHATSAPP</span>
      <h1>Calculadora de Precios para Tortas y Repostería</h1>
      <p class="lead" style="margin-left:0;">Calcula el precio justo de tus tortas, cupcakes y postres incluyendo ingredientes, caja, gas/horno y tu mano de obra — y copia la cotización lista para WhatsApp.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="rp-prod">Nombre del Producto</label><input id="rp-prod" type="text" value="Torta de Chocolate Personalizada (15 porciones)" oninput="calcRep()"></div>
          <div class="field"><label for="rp-ing">Costo de Ingredientes (<span class="currency-sym">$</span>)</label><input id="rp-ing" type="number" value="9.20" min="0" step="0.1" oninput="calcRep()"></div>
          <div class="field"><label for="rp-emp">Caja, Base, Cinta y Stickers (<span class="currency-sym">$</span>)</label><input id="rp-emp" type="number" value="2.80" min="0" step="0.1" oninput="calcRep()"></div>
          <div class="field"><label for="rp-gas">Horno, Gas y Electricidad (<span class="currency-sym">$</span>)</label><input id="rp-gas" type="number" value="1.10" min="0" step="0.1" oninput="calcRep()"></div>
          <div class="field"><label for="rp-hrs">Horas de Trabajo (Horneado + Decoración)</label><input id="rp-hrs" type="number" value="2.5" min="0" step="0.25" oninput="calcRep()"></div>
          <div class="field"><label for="rp-tar">Tu Tarifa por Hora (<span class="currency-sym">$</span>/h)</label><input id="rp-tar" type="number" value="7.50" min="0" step="0.5" oninput="calcRep()"></div>
          <div class="field"><label for="rp-marg">Margen de Ganancia del Negocio (%)</label><input id="rp-marg" type="number" value="40" min="5" max="80" oninput="calcRep()"></div>
        </div>
        <div>
          <div class="card">
            <div class="metric-box"><div class="metric-label">Costo Total Real (Insumos + Mano de Obra)</div><div class="metric-val" id="rp-cost" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Precio Recomendado al Cliente</div><div class="metric-val" id="rp-pvp">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Anticipo 50% Sugerido para Reservar</div><div class="metric-val" id="rp-ant" style="color:#f59e0b;">$0.00</div></div>
            <label style="font-size:0.9rem; font-weight:600; display:block; margin-bottom:8px;">Cotización Lista para WhatsApp</label>
            <div id="rp-wa" class="code-box"></div>
            <div class="btn-row">
              <button class="btn btn-primary" type="button" onclick="copyTextById('rp-wa', this)">Copiar Mensaje para WhatsApp</button>
            </div>
          </div>
          {render_upsell_card(p_rep, "Cotiza Todo tu Catálogo y Agenda Pedidos con Anticipos en Excel")}
        </div>
      </div>
    </section>
    """
    script5 = """<script>
    function calcRep() {
      const prod = document.getElementById('rp-prod').value || 'Postre artesanal';
      const ing = parseFloat(document.getElementById('rp-ing').value) || 0;
      const emp = parseFloat(document.getElementById('rp-emp').value) || 0;
      const gas = parseFloat(document.getElementById('rp-gas').value) || 0;
      const hrs = parseFloat(document.getElementById('rp-hrs').value) || 0;
      const tar = parseFloat(document.getElementById('rp-tar').value) || 0;
      const marg = Math.min(0.85, (parseFloat(document.getElementById('rp-marg').value) || 0) / 100);
      const cost = ing + emp + gas + (hrs * tar);
      const pvp = cost / (1 - marg);
      const ant = pvp * 0.5;
      document.getElementById('rp-cost').textContent = fmtMoney(cost);
      document.getElementById('rp-pvp').textContent = fmtMoney(pvp);
      document.getElementById('rp-ant').textContent = fmtMoney(ant);
      document.getElementById('rp-wa').textContent =
        "Hola! Gracias por escribirnos. Aquí tienes tu cotización:\\n\\n" +
        "• Producto: " + prod + "\\n" +
        "• Precio total: " + fmtMoney(pvp) + " (incluye presentación en caja y empaque)\\n" +
        "• Reserva de fecha: 50% de anticipo (" + fmtMoney(ant) + ") y 50% contra entrega.\\n\\n" +
        "¿Para qué fecha y horario te gustaría agendarlo?";
    }
    window.recalcActiveTool = calcRep;
    calcRep();
    </script>"""
    pages["calculadora-precios-pasteleria-reposteria"] = _tool_shell(
        "calculadora-precios-pasteleria-reposteria",
        "Calculadora de Precios para Tortas y Repostería | MargenChef",
        "Calcula cuánto cobrar por tus tortas, cupcakes y postres incluyendo ingredientes, caja, horno y horas de trabajo, con mensaje listo para WhatsApp.",
        body5,
        script5,
        "Costo Total = Ingredientes + Empaque + Horno/Luz + (Horas × Tarifa/h). Precio Recomendado = Costo Total / (1 - Margen del Negocio %).",
        [
            ("¿Por qué muchas reposteras trabajan mucho y sienten que no ganan?", "Porque solo multiplican el costo de los ingredientes por 2 o por 3 sin sumar su tiempo de decoración, cajas doradas ni el gas del horno."),
            ("¿Cuánto anticipo pedir en pedidos personalizados?", "Siempre pide el 50% por adelantado para comprar insumos frescos y asegurar la fecha en tu agenda."),
            ("¿Qué margen de ganancia usar además de mi sueldo por hora?", "Entre 30% y 45% de margen del negocio para reinvertir en moldes, batidoras y publicidad."),
        ],
        [
            ("Costo de Receta y Precio de Venta", "calculadora-costo-receta-precio-venta.html"),
            ("Calculadora de Merma", "calculadora-merma-rendimiento-alimentos.html"),
            ("Precios Rappi / PedidosYa", "calculadora-comisiones-rappi-pedidosya-ubereats.html"),
        ],
        base_url,
        p_rep,
    )

    # 6. Calculadora de Prime Cost
    body6 = f"""
    <section class="section">
      <span class="pill">INDICADOR GERENCIAL</span>
      <h1>Calculadora de Prime Cost (Alimentos + Personal)</h1>
      <p class="lead" style="margin-left:0;">Mide el indicador número uno de rentabilidad en restaurantes: la suma de tu costo de alimentos más tu costo total de personal.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="pc-vta">Ventas Totales del Mes (<span class="currency-sym">$</span>)</label><input id="pc-vta" type="number" value="18500" min="1" oninput="calcPrime()"></div>
          <div class="field"><label for="pc-alim">Costo de Alimentos y Bebidas del Mes (<span class="currency-sym">$</span>)</label><input id="pc-alim" type="number" value="5600" min="0" oninput="calcPrime()"></div>
          <div class="field"><label for="pc-nom">Costo Total de Personal / Nómina (<span class="currency-sym">$</span>)</label><input id="pc-nom" type="number" value="4900" min="0" oninput="calcPrime()"></div>
        </div>
        <div>
          <div class="card" id="pc-summary">
            <div class="metric-box"><div class="metric-label">Food Cost (%)</div><div class="metric-val" id="pc-fc" style="color:#38bdf8;">0%</div></div>
            <div class="metric-box"><div class="metric-label">Labor Cost / Nómina (%)</div><div class="metric-val" id="pc-lc">0%</div></div>
            <div class="metric-box"><div class="metric-label">Prime Cost Total (Meta &le; 60%)</div><div class="metric-val" id="pc-tot" style="color:#f59e0b;">0%</div></div>
            <div class="metric-box"><div class="metric-label">Diagnóstico Operativo</div><div class="metric-val" id="pc-diag" style="font-size:1.15rem;">—</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('pc-summary', this)">Copiar Prime Cost</button>
          </div>
          {render_upsell_card(p_fin, "Lleva tu Prime Cost y Flujo de Caja Mensual en Excel")}
        </div>
      </div>
    </section>
    """
    script6 = """<script>
    function calcPrime() {
      const vta = Math.max(1, parseFloat(document.getElementById('pc-vta').value) || 1);
      const alim = parseFloat(document.getElementById('pc-alim').value) || 0;
      const nom = parseFloat(document.getElementById('pc-nom').value) || 0;
      const fc = (alim / vta) * 100;
      const lc = (nom / vta) * 100;
      const pc = fc + lc;
      document.getElementById('pc-fc').textContent = fc.toFixed(1) + '%';
      document.getElementById('pc-lc').textContent = lc.toFixed(1) + '%';
      document.getElementById('pc-tot').textContent = pc.toFixed(1) + '%';
      const diag = pc <= 60 ? 'SALUDABLE (<= 60%)' : (pc <= 65 ? 'PRECAUCIÓN (61% - 65%)' : 'PELIGRO: MARGEN EN RIESGO (> 65%)');
      document.getElementById('pc-diag').textContent = diag;
    }
    window.recalcActiveTool = calcPrime;
    calcPrime();
    </script>"""
    pages["calculadora-prime-cost-restaurante"] = _tool_shell(
        "calculadora-prime-cost-restaurante",
        "Calculadora de Prime Cost para Restaurantes | MargenChef",
        "Calcula gratis tu Food Cost, Labor Cost y Prime Cost mensual y verifica si tu restaurante está dentro del límite saludable del 60%.",
        body6,
        script6,
        "Prime Cost (%) = ((Costo Alimentos + Costo Personal) / Ventas Totales) × 100. La regla de oro en gastronomía es mantenerlo igual o menor al 60%.",
        [
            ("¿Por qué el Prime Cost es más importante que el Food Cost solo?", "Porque puedes tener comida barata (25%) pero demasiados empleados (42%), sumando 67% y dejando al restaurante sin utilidad."),
            ("¿Incluye el costo de cargas sociales o beneficios del personal?", "Sí, debes sumar sueldos brutos más aportes y bonificaciones."),
            ("¿Cada cuánto revisar el Prime Cost?", "Al menos una vez al mes (idealmente cada semana en negocios de alto volumen)."),
        ],
        [
            ("Punto de Equilibrio Restaurante", "calculadora-punto-equilibrio-restaurante.html"),
            ("Costo de Receta y Precio de Venta", "calculadora-costo-receta-precio-venta.html"),
            ("Ingeniería de Menú", "calculadora-rentabilidad-menu-platos.html"),
        ],
        base_url,
        p_fin,
    )

    # 7. Calculadora de Ingeniería de Menú
    body7 = f"""
    <section class="section">
      <span class="pill">MATRIZ ESTRATÉGICA</span>
      <h1>Calculadora de Ingeniería de Menú (Matriz de Platos)</h1>
      <p class="lead" style="margin-left:0;">Evalúa cualquier plato de tu carta para saber si es Estrella, Caballito de Batalla, Rompecabezas o Perro según su margen y ventas.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="im-pvp">Precio de Venta del Plato (<span class="currency-sym">$</span>)</label><input id="im-pvp" type="number" value="13.50" min="0" step="0.1" oninput="calcMenu()"></div>
          <div class="field"><label for="im-cost">Costo Directo del Plato (<span class="currency-sym">$</span>)</label><input id="im-cost" type="number" value="3.90" min="0" step="0.1" oninput="calcMenu()"></div>
          <div class="field"><label for="im-uds">Unidades Vendidas al Mes</label><input id="im-uds" type="number" value="210" min="0" oninput="calcMenu()"></div>
          <div class="field"><label for="im-avgm">Margen Promedio de tu Menú (<span class="currency-sym">$</span>)</label><input id="im-avgm" type="number" value="6.80" min="0" step="0.1" oninput="calcMenu()"></div>
          <div class="field"><label for="im-avgu">Unidades Promedio por Plato (70% regla menú)</label><input id="im-avgu" type="number" value="150" min="0" oninput="calcMenu()"></div>
        </div>
        <div>
          <div class="card" id="im-summary">
            <div class="metric-box"><div class="metric-label">Margen Unitario del Plato</div><div class="metric-val" id="im-marg">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Ganancia Total Mensual de este Plato</div><div class="metric-val" id="im-tot" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Clasificación en Ingeniería de Menú</div><div class="metric-val" id="im-cls">—</div></div>
            <div class="metric-box"><div class="metric-label">Acción Recomendada</div><div class="metric-val" id="im-act" style="font-size:1.05rem; color:#e2e8f0;">—</div></div>
          </div>
          {render_upsell_card(p_rec, "Clasifica Automáticamente Toda tu Carta en Excel")}
        </div>
      </div>
    </section>
    """
    script7 = """<script>
    function calcMenu() {
      const pvp = parseFloat(document.getElementById('im-pvp').value) || 0;
      const cost = parseFloat(document.getElementById('im-cost').value) || 0;
      const uds = parseFloat(document.getElementById('im-uds').value) || 0;
      const avgM = parseFloat(document.getElementById('im-avgm').value) || 0;
      const avgU = parseFloat(document.getElementById('im-avgu').value) || 0;
      const marg = pvp - cost;
      const tot = marg * uds;
      const hiM = marg >= avgM;
      const hiU = uds >= avgU;
      let cls = 'PERRO', act = 'Evalúa eliminarlo de la carta o reformularlo por completo.';
      if (hiM && hiU) { cls = 'ESTRELLA'; act = 'Mantén calidad y destácalo visualmente en el menú y combos.'; }
      else if (!hiM && hiU) { cls = 'CABALLITO DE BATALLA'; act = 'Sube ligeramente el precio o reduce 5%–10% el costo sin bajar calidad.'; }
      else if (hiM && !hiU) { cls = 'ROMPECABEZAS'; act = 'Mejora su foto, descripción o recomiéndalo con meseros para vender más.'; }
      document.getElementById('im-marg').textContent = fmtMoney(marg);
      document.getElementById('im-tot').textContent = fmtMoney(tot);
      document.getElementById('im-cls').textContent = cls;
      document.getElementById('im-act').textContent = act;
    }
    window.recalcActiveTool = calcMenu;
    calcMenu();
    </script>"""
    pages["calculadora-rentabilidad-menu-platos"] = _tool_shell(
        "calculadora-rentabilidad-menu-platos",
        "Calculadora de Ingeniería de Menú (Matriz de Platos) | MargenChef",
        "Clasifica los platos de tu restaurante en Estrella, Caballito, Rompecabezas o Perro para saber qué precios subir y qué platos destacar.",
        body7,
        script7,
        "Se compara el Margen Unitario (Precio - Costo) contra el margen promedio del menú, y las Ventas Mensuales contra el promedio de popularidad (regla del 70%).",
        [
            ("¿Qué hago con un plato Caballito de Batalla (se vende mucho pero deja poco)?", "Sube su precio un 5%–8% o ajusta la porción de guarnición cara; al ser muy pedido genera mucha utilidad extra al instante."),
            ("¿Debo borrar todos los platos Perro?", "Solo si no cumplen una función clave (por ejemplo, opción infantil o vegetariana imprescindible)."),
            ("¿Sirve para carta de postres o bebidas?", "Sí, aplica exactamente igual para cafeterías, pastelerías y bares."),
        ],
        [
            ("Costo de Receta y Precio de Venta", "calculadora-costo-receta-precio-venta.html"),
            ("Precios Rappi / PedidosYa", "calculadora-comisiones-rappi-pedidosya-ubereats.html"),
            ("Prime Cost Restaurante", "calculadora-prime-cost-restaurante.html"),
        ],
        base_url,
        p_rec,
    )

    # 8. Calculadora de Costo y Margen para Café y Bebidas
    body8 = f"""
    <section class="section">
      <span class="pill">CAFETERÍAS Y BARES</span>
      <h1>Calculadora de Costo y Margen para Café y Bebidas</h1>
      <p class="lead" style="margin-left:0;">Calcula el costo exacto por vaso (café, leche, jarabes, hielo, vaso, tapa y sorbete) y descubre tu margen real.</p>
      <div class="calc-layout">
        <div class="card">
          <div class="field"><label for="cf-grano">Costo Café / Té / Base por Vaso (<span class="currency-sym">$</span>)</label><input id="cf-grano" type="number" value="0.34" min="0" step="0.02" oninput="calcCafe()"></div>
          <div class="field"><label for="cf-leche">Leche, Jarabe y Toppings (<span class="currency-sym">$</span>)</label><input id="cf-leche" type="number" value="0.38" min="0" step="0.02" oninput="calcCafe()"></div>
          <div class="field"><label for="cf-vaso">Vaso, Tapa, Fajilla y Sorbete (<span class="currency-sym">$</span>)</label><input id="cf-vaso" type="number" value="0.22" min="0" step="0.02" oninput="calcCafe()"></div>
          <div class="field"><label for="cf-pvp">Precio de Venta al Público (<span class="currency-sym">$</span>)</label><input id="cf-pvp" type="number" value="3.80" min="0.1" step="0.1" oninput="calcCafe()"></div>
        </div>
        <div>
          <div class="card" id="cf-summary">
            <div class="metric-box"><div class="metric-label">Costo Total por Bebida</div><div class="metric-val" id="cf-cost" style="color:#38bdf8;">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Utilidad Bruta por Vaso</div><div class="metric-val" id="cf-util">$0.00</div></div>
            <div class="metric-box"><div class="metric-label">Porcentaje de Costo (Beverage Cost)</div><div class="metric-val" id="cf-pct" style="color:#f59e0b;">0%</div></div>
            <div class="metric-box"><div class="metric-label">Margen Bruto Real</div><div class="metric-val" id="cf-marg">0%</div></div>
            <button class="btn btn-secondary" type="button" onclick="copyTextById('cf-summary', this)">Copiar Costeo Bebida</button>
          </div>
          {render_upsell_card(p_fin, "Controla Ventas, Compras y Rentabilidad de tu Cafetería en Excel")}
        </div>
      </div>
    </section>
    """
    script8 = """<script>
    function calcCafe() {
      const c = (parseFloat(document.getElementById('cf-grano').value) || 0)
              + (parseFloat(document.getElementById('cf-leche').value) || 0)
              + (parseFloat(document.getElementById('cf-vaso').value) || 0);
      const pvp = Math.max(0.01, parseFloat(document.getElementById('cf-pvp').value) || 0.01);
      const util = pvp - c;
      const pct = (c / pvp) * 100;
      const marg = 100 - pct;
      document.getElementById('cf-cost').textContent = fmtMoney(c);
      document.getElementById('cf-util').textContent = fmtMoney(util);
      document.getElementById('cf-pct').textContent = pct.toFixed(1) + '%';
      document.getElementById('cf-marg').textContent = marg.toFixed(1) + '%';
    }
    window.recalcActiveTool = calcCafe;
    calcCafe();
    </script>"""
    pages["calculadora-margen-ganancia-bebidas-cafe"] = _tool_shell(
        "calculadora-margen-ganancia-bebidas-cafe",
        "Calculadora de Costo y Margen para Café y Bebidas | MargenChef",
        "Calcula el costo por taza o vaso en tu cafetería incluyendo grano, leche, jarabes y descartables, y obtén tu margen bruto.",
        body8,
        script8,
        "Costo Bebida = Base + Leche/Jarabes + Vaso/Tapa/Sorbete. Margen Bruto (%) = ((Precio Venta - Costo Bebida) / Precio Venta) × 100.",
        [
            ("¿Cuál es el porcentaje de costo ideal para café y bebidas?", "En café espresso y bebidas frías el costo ideal está entre 18% y 25%, lo que deja 75%–82% de margen bruto para cubrir local y baristas."),
            ("¿Tanto pesa el vaso descartable en la utilidad?", "En bebidas para llevar, el vaso, tapa y fajilla pueden representar hasta el 25%–35% de todo el costo directo."),
            ("¿Cómo subo el ticket en cafetería fácilmente?", "Agrupa café + croissant o brownie con un combo que eleve la venta promedio sin duplicar el trabajo de barra."),
        ],
        [
            ("Punto de Equilibrio Restaurante", "calculadora-punto-equilibrio-restaurante.html"),
            ("Calculadora de Repostería", "calculadora-precios-pasteleria-reposteria.html"),
            ("Precios Rappi / PedidosYa", "calculadora-comisiones-rappi-pedidosya-ubereats.html"),
        ],
        base_url,
        p_fin,
    )

    return pages
