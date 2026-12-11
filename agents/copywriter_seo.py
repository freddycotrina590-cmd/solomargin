"""Agent 3: Copywriter & SEO Agent — genera 5 guías SEO en español, RSS, sitemap y materiales de venta LATAM."""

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
        "slug": "como-calcular-costo-receta-y-food-cost",
        "title": "Cómo Calcular el Costo Real de una Receta y Fijar tu Precio de Venta",
        "description": "Guía práctica con fórmula exacta de escandallo: incluye merma de ingredientes, empaque, Food Cost objetivo (28%–32%) y margen por porción.",
        "tool_slug": "calculadora-costo-receta-precio-venta",
        "tool_label": "Calculadora de Costo de Receta",
        "product_slug": "sistema-costeo-recetas-pro",
        "sections": [
            (
                "Por qué multiplicar el costo por 3 ya no funciona",
                "Muchos restaurantes y emprendedores multiplican sus ingredientes por 3 sin descontar mermas reales ni empaques. Si un corte pierde 18% al limpiarse y además agregas envase y salsas, tu Food Cost real puede saltar al 42% sin que lo notes.",
            ),
            (
                "La fórmula exacta del escandallo rentable",
                "1) Calcula el costo útil dividiendo el precio de compra entre (1 - Merma %). 2) Divide entre las porciones reales de la receta y suma el empaque. 3) Divide el costo total por porción entre tu Food Cost objetivo (por ejemplo 0.30 para un 30%).",
            ),
            (
                "Ejemplo numérico rápido",
                "Si un plato cuesta $3.60 entre insumos con merma y empaque, y buscas un Food Cost del 30%, tu precio en salón debe ser $3.60 / 0.30 = $12.00 ($8.40 de utilidad bruta por plato).",
            ),
        ],
    },
    {
        "slug": "como-fijar-precios-en-rappi-pedidosya-y-ubereats-sin-perder-dinero",
        "title": "Cómo Fijar Precios en Rappi, PedidosYa y Uber Eats sin Regalar tu Ganancia",
        "description": "Aprende la fórmula gross-up exacta para compensar comisiones del 27%–30%, IVA/IGV sobre comisión y empaques de delivery.",
        "tool_slug": "calculadora-comisiones-rappi-pedidosya-ubereats",
        "tool_label": "Calculadora de Comisiones Delivery",
        "product_slug": "sistema-costeo-recetas-pro",
        "sections": [
            (
                "El error clásico de subir solo 28% cuando la app cobra 28%",
                "Si vendes un plato a $10 en salón y lo subes a $12.80 en Rappi, la app cobrará comisión + impuesto sobre $12.80 (casi 33% efectivo). Al descontar envase térmico y comisión, terminarás ganando mucho menos que en tu local.",
            ),
            (
                "La fórmula exacta para mantener tu utilidad en soles o dólares",
                "Multiplica la comisión por (1 + IVA/IGV de tu país) para obtener la comisión efectiva. Luego calcula: Precio App = (Costo Plato + Utilidad Salón + Empaque Delivery) / (1 - Comisión Efectiva).",
            ),
            (
                "Cómo evitar quejas de clientes por la diferencia de precio",
                "Crea combos exclusivos en delivery (plato + bebida o guarnición extra) o incluye beneficios de envío para que el cliente perciba más valor en lugar de comparar plato contra plato.",
            ),
        ],
    },
    {
        "slug": "como-calcular-precios-de-tortas-y-reposteria-desde-casa",
        "title": "Cómo Calcular el Precio de Tortas y Repostería desde Casa sin Trabajar Gratis",
        "description": "Incluye gramos exactos de insumos, cajas doradas, gas del horno, tus horas de decoración y un margen real para hacer crecer tu pastelería.",
        "tool_slug": "calculadora-precios-pasteleria-reposteria",
        "tool_label": "Calculadora de Precios para Repostería",
        "product_slug": "kit-rentabilidad-reposteria",
        "sections": [
            (
                "Por qué las reposteras sienten que venden mucho pero no ven dinero",
                "Decorar una torta personalizada toma 2 a 4 horas de trabajo especializado. Si solo multiplicas los ingredientes por 2.5, estás pagando la caja, el horno y tu tiempo de tu propio bolsillo.",
            ),
            (
                "Los 4 bloques que nunca pueden faltar en tu cotización",
                "Suma: 1) Ingredientes pesados por gramo, 2) Base + caja + stickers + cinta, 3) Gas/electricidad del horno y 4) Tus horas reales multiplicadas por tu tarifa por hora. Sobre ese costo total aplica tu margen del negocio (35%–45%).",
            ),
            (
                "Cobra 50% de anticipo siempre",
                "Agenda cada pedido únicamente con el 50% abonado para financiar tus insumos frescos y proteger tu calendario contra cancelaciones.",
            ),
        ],
    },
    {
        "slug": "punto-de-equilibrio-y-prime-cost-para-restaurantes",
        "title": "Punto de Equilibrio y Prime Cost: Los 2 Números que Salvan a un Restaurante",
        "description": "Descubre cuántos clientes diarios necesitas para no perder dinero y cómo mantener tu Prime Cost (alimentos + nómina) debajo del 60%.",
        "tool_slug": "calculadora-punto-equilibrio-restaurante",
        "tool_label": "Calculadora de Punto de Equilibrio",
        "product_slug": "control-financiero-restaurante",
        "sections": [
            (
                "Qué es el Punto de Equilibrio diario y por qué te da claridad",
                "Suma alquiler, nómina fija, luz, agua, gas y software. Divide ese total entre (1 - Costo Variable %). El resultado es la venta mínima mensual; divídelo entre tus días abiertos y tu ticket promedio para saber tus pedidos mínimos diarios.",
            ),
            (
                "Prime Cost: la regla del 60%",
                "En gastronomía saludable, Costo de Alimentos + Costo Total de Personal no debe superar el 60% de tus ventas. Si sube al 68%, casi todo el efectivo se va antes de pagar alquiler e impuestos.",
            ),
            (
                "Cómo mejorar ambos indicadores esta misma semana",
                "Destaca tus platos Estrella (alto margen + alta venta), ajusta gramajes de acompañamientos costosos y revisa turnos muertos de personal.",
            ),
        ],
    },
    {
        "slug": "como-controlar-la-merma-en-cocina-y-subir-tu-margen",
        "title": "Cómo Controlar la Merma en Cocina y Subir tu Margen 5% sin Subir Precios",
        "description": "Mide el rendimiento real al limpiar proteínas y vegetales, corrige tus escandallos y evita fugas invisibles de dinero en compras.",
        "tool_slug": "calculadora-merma-rendimiento-alimentos",
        "tool_label": "Calculadora de Merma y Rendimiento",
        "product_slug": "sistema-costeo-recetas-pro",
        "sections": [
            (
                "La fuga silenciosa entre lo que compras y lo que sirves",
                "Si compras lomo a $11.50/kg y tras limpiar grasa y puntas te quedan 850 gramos útiles, cada kilo limpio en el plato realmente te costó $13.53.",
            ),
            (
                "Protocolo de 3 pasos para reducir desperdicios",
                "1) Pesa lotes de prueba cada mes al cambiar proveedor. 2) Usa el peso neto útil en todas tus recetas. 3) Estandariza porciones en cocina con balanza y cucharas medidoras.",
            ),
            (
                "Transforma mermas limpias en ingresos",
                "Los recortes de vegetales y huesos sirven para fondos y caldos base; la fruta madura en pastelería pasa a mermeladas y rellenos.",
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
        base_url = settings.get("site_base_url", "https://freddycotrina590-cmd.github.io/solomargin").rstrip("/")
        products_by_slug = {p["slug"]: p for p in monetization.get("products", [])}

        blog_dir = self.dist_dir / "blog"
        blog_dir.mkdir(parents=True, exist_ok=True)
        for old_blog in blog_dir.glob("*.html"):
            old_blog.unlink()

        artifacts: list[Path] = []
        og_img = f"{base_url}/assets/og-cover.png" if base_url else ""

        # Blog index
        index_cards = []
        for art in ARTICLES:
            index_cards.append(
                f"""
                <article class="card">
                  <span class="pill">GUÍA PRÁCTICA</span>
                  <h2 style="margin:10px 0 8px;">{html.escape(art['title'])}</h2>
                  <p style="color:var(--muted);">{html.escape(art['description'])}</p>
                  <a class="btn btn-secondary" href="{html.escape(art['slug'])}.html">Leer guía &rarr;</a>
                </article>
                """
            )
        blog_index_body = f"""
        <section class="hero" style="padding-bottom:16px;">
          <div class="hero-badge">Guías Prácticas de Costeo y Rentabilidad</div>
          <h1>Guías Gastronómicas de MargenChef</h1>
          <p class="lead">Fórmulas claras para costear recetas, fijar precios en apps de delivery, cotizar repostería y controlar tu restaurante.</p>
        </section>
        <section class="section"><div class="grid grid-3">{''.join(index_cards)}</div></section>
        """
        blog_index_path = blog_dir / "index.html"
        blog_index_path.write_text(
            render_page_shell(
                "Guías de Costeo de Recetas, Delivery y Repostería | MargenChef",
                "Aprende a calcular costos de recetas, merma, comisiones Rappi/PedidosYa/Uber Eats, precios de repostería y Prime Cost.",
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
                extra_link_html='<a class="btn btn-secondary" href="../store/index.html">Ver Sistemas Excel</a>',
            )
            art_body = f"""
            <article class="section" style="max-width:780px; margin:0 auto;">
              <span class="pill">GUÍA MARGENCHEF</span>
              <h1>{html.escape(art['title'])}</h1>
              <p class="lead" style="margin-left:0;">{html.escape(art['description'])}</p>
              <div class="card" style="margin-bottom:24px;">
                {sections_html}
                <div class="btn-row" style="margin-top:20px;">
                  <a class="btn btn-primary" href="../tools/{html.escape(art['tool_slug'])}.html">Abrir {html.escape(art['tool_label'])} Gratis &rarr;</a>
                </div>
              </div>
              <div class="upsell-box">
                <span class="pill">SISTEMA EXCEL PRO · ${prod['price_usd']:.0f} USD</span>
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
                "inLanguage": "es",
                "author": {"@type": "Organization", "name": "MargenChef"},
            }
            art_path = blog_dir / f"{art['slug']}.html"
            art_path.write_text(
                render_page_shell(
                    f"{art['title']} | MargenChef",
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

        # sitemap.xml, robots.txt, feed.xml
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

        pub_rfc2822 = format_datetime(datetime.now(timezone.utc))
        rss_items = []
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
            "  <title>MargenChef — Guías de Costeo Gastronómico, Delivery y Repostería</title>\n"
            f"  <link>{html.escape(base_url)}/</link>\n"
            "  <description>Calculadoras gratuitas y guías prácticas de rentabilidad para restaurantes, dark kitchens y reposterías.</description>\n"
            "  <language>es</language>\n"
            + "\n".join(rss_items)
            + "\n</channel>\n</rss>\n",
            encoding="utf-8",
        )
        artifacts.append(feed_path)

        artifacts.extend(self._write_distribution_kits(monetization.get("products", []), base_url))

        return {
            "status": "ok",
            "summary": f"{len(ARTICLES)} guías SEO en español, sitemap.xml, feed.xml y kits LATAM generados.",
            "artifacts": [str(p.relative_to(self.root_dir)) for p in artifacts],
            "metrics": {
                "articles_published": len(ARTICLES),
                "sitemap_urls": len(urls),
            },
        }

    def _write_distribution_kits(self, products: list[dict[str, Any]], base_url: str) -> list[Path]:
        org_dir = self.distribution_dir / "organic_articles"
        org_dir.mkdir(parents=True, exist_ok=True)
        for old_md in org_dir.glob("*.md"):
            old_md.unlink()
        for old_top in self.distribution_dir.glob("*.md"):
            old_top.unlink()

        written: list[Path] = []

        # 1. Markdown drafts with canonical_url
        for art in ARTICLES:
            canonical = f"{base_url}/blog/{art['slug']}.html"
            tool_url = f"{base_url}/tools/{art['tool_slug']}.html"
            md = [
                "---",
                f"title: \"{art['title']}\"",
                f"description: \"{art['description']}\"",
                f"canonical_url: {canonical}",
                "tags: gastronomia, restaurantes, excel, emprendimiento",
                "---\n",
                f"# {art['title']}\n",
                f"{art['description']}\n",
            ]
            for h, body in art["sections"]:
                md.append(f"## {h}\n\n{body}\n")
            md.append(f"Prueba la calculadora gratuita aquí: [{art['tool_label']}]({tool_url})\n")
            p = org_dir / f"{art['slug']}.md"
            p.write_text("\n".join(md), encoding="utf-8")
            written.append(p)

        # 2. Fichas listas para Gumroad Discover y Payhip
        fichas = ["# Fichas Listas para Gumroad Discover (Tráfico Propio) y Payhip\n"]
        for p in products:
            fichas.append(
                f"## {p['name']} — ${p['price_usd']:.0f} USD\n"
                f"- **Archivo ZIP:** `products/{p['zip_filename']}`\n"
                f"- **Portada PNG:** `products/covers/{p['slug']}-cover.png`\n"
                f"- **Título:** {p['name']}\n"
                f"- **Descripción para pegar:**\n"
                f"  {p['short_desc']}\n\n"
                f"  Incluye archivo `.xlsx` con fórmulas automáticas, gráficos nativos, formato condicional (semáforos) y guías prácticas. "
                f"Funciona en Microsoft Excel y Google Sheets sin macros. Descarga ZIP inmediata.\n"
                f"- **Categoría sugerida en Gumroad Discover:** Business & Money -> Spreadsheets / Templates\n"
                f"- **Tags:** excel restaurante, costeo de recetas, escandallo, reposteria, rappi, pedidosya, plantilla excel\n"
            )
        fichas_path = self.distribution_dir / "fichas_gumroad_payhip.md"
        fichas_path.write_text("\n".join(fichas), encoding="utf-8")
        written.append(fichas_path)

        # 3. Guiones TikTok / Reels / Pinterest (20-30s)
        guiones = f"""# 5 Guiones Cortos (TikTok / Instagram Reels / YouTube Shorts / Pinterest)

## Guion 1 — El error de Rappi / PedidosYa (Gancho fuerte)
- **Texto en pantalla (0-3s):** Si vendes a $10 en tu local y a $12.80 en Rappi, ESTÁS PERDIENDO PLATA.
- **Guion (3-20s):** La app cobra 28% + IVA sobre el precio FINAL ya subido, más envase. Por eso subir 28% no alcanza. En la calculadora gratis de MargenChef pones tu costo, empaque y app, y te da el precio exacto para no regalar tu margen.
- **CTA (20-25s):** Enlace gratis en bio (`{base_url}/tools/calculadora-comisiones-rappi-pedidosya-ubereats.html`).

## Guion 2 — Repostería desde casa
- **Texto en pantalla (0-3s):** ¿Haces tortas y sientes que trabajas gratis?
- **Guion (3-20s):** Multiplicar ingredientes x3 no cubre caja dorada, gas del horno ni tus 3 horas decorando. Usa nuestra calculadora gratis para cotizar tortas y copiar el mensaje directo a WhatsApp con el 50% de anticipo.
- **CTA:** `{base_url}/tools/calculadora-precios-pasteleria-reposteria.html`

## Guion 3 — Merma invisible en carnes
- **Texto en pantalla:** Si compras 1 kg a $11.50 y limpias 20%, NO te costó $11.50.
- **Guion:** Te costó $14.38 el kilo limpio. Si no ajustas la merma, pierdes margen en cada plato. Calcúlalo gratis en segundos.
- **CTA:** `{base_url}/tools/calculadora-merma-rendimiento-alimentos.html`

## Guion 4 — Punto de equilibrio diario
- **Texto en pantalla:** ¿Cuántos platos al día necesitas vender solo para no perder dinero?
- **Guion:** Alquiler + nómina + servicios dividido entre tu margen de contribución te da tus tickets mínimos diarios exactos.
- **CTA:** `{base_url}/tools/calculadora-punto-equilibrio-restaurante.html`

## Guion 5 — Pinterest Pin (Alta duración)
- **Título del Pin:** Calculadora Gratis de Costeo de Recetas y Precios para Repostería / Rappi
- **Descripción:** Calcula gratis Food Cost %, merma, precios para Rappi/PedidosYa/Uber Eats y cotiza tortas con mano de obra incluida. Descarga también las plantillas Excel Pro con gráficos.
- **URL destino:** `{base_url}/`
"""
        guiones_path = self.distribution_dir / "guiones_tiktok_reels_pinterest.md"
        guiones_path.write_text(guiones.strip() + "\n", encoding="utf-8")
        written.append(guiones_path)

        # 4. Mensajes de aporte real en comunidades sin spam
        comunidades = f"""# Plantillas de Aporte de Valor (Grupos Facebook / Reddit / LinkedIn / WhatsApp)

## Para grupos de Repostería / Pastelería Emprendedora
"Cuando empecé a costear tortas me di cuenta de que multiplicar los ingredientes por 3 dejaba por fuera la caja, la cinta, el gas y las horas de decoración. Dejo aquí una calculadora gratuita sin registro donde pones esos 4 datos y te arma hasta el mensaje con el 50% de anticipo para WhatsApp: {base_url}/tools/calculadora-precios-pasteleria-reposteria.html"

## Para grupos de Dueños de Restaurantes / Dark Kitchens (Rappi / PedidosYa)
"Por si a alguien le sirve para ajustar precios en apps de delivery: si la app cobra 28% + IVA sobre el total, no basta con subir 28%. La fórmula real es `(Costo + Utilidad Salón + Empaque) / (1 - Comisión Efectiva)`. Hicimos esta calculadora gratuita para sacarlo en 10 segundos: {base_url}/tools/calculadora-comisiones-rappi-pedidosya-ubereats.html"
"""
        comunidades_path = self.distribution_dir / "mensajes_comunidades_sin_spam.md"
        comunidades_path.write_text(comunidades.strip() + "\n", encoding="utf-8")
        written.append(comunidades_path)

        return written
