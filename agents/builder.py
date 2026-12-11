"""Agent 2: Builder Agent — construye los 3 kits Excel Pro (.zip) y el sitio estático MargenChef en dist/."""

from __future__ import annotations

import hashlib
import shutil
import zipfile
from pathlib import Path
from typing import Any

from .base import BaseAgent, read_json, utc_now_iso, write_json
from .cover_generator import generate_all_covers
from .web_assets import (
    STYLES_CSS,
    build_app_js,
    render_home_page,
    render_store_page,
    render_tool_pages,
)
from .xlsx_builder import (
    build_control_financiero_restaurante,
    build_kit_rentabilidad_reposteria,
    build_sistema_costeo_recetas_pro,
)

GUIA_ESCANDALLO_MD = """# Guía Rápida — Sistema de Costeo de Recetas PRO

1. Abre `Sistema_Costeo_Recetas_PRO.xlsx`.
2. Empieza en **`Base_Insumos`**: edita las **celdas azules** (Precio Compra, Cantidad, Unidad, Merma %). Las **celdas verdes** calculan automáticamente el costo real por gramo/ml/unidad útil.
3. Pasa a **`Escandallo_Recetas`**: selecciona el insumo principal desde la lista desplegable y ajusta gramos y empaque. El semáforo marca automáticamente **RENTABLE (<=30%)**, **REVISAR (31%–35%)** o **ALERTA (>35%)**.
4. Revisa **`Precios_Delivery_Apps`**: ajusta tu comisión de Rappi, PedidosYa o Uber Eats + IVA/IGV y copia el precio mínimo exacto para no perder dinero en apps.
5. Usa **`Ingenieria_Menu`** para detectar tus platos **ESTRELLA** y **CABALLITO DE BATALLA**.
"""

CONTROL_PROVEEDORES_MD = """# Checklist Semanal de Compras y Control de Merma

- [ ] **Verificar pesos reales al recibir mercadería:** pesa carnes, pescados y frutas antes de firmar la guía.
- [ ] **Registrar variaciones > 5% en `Base_Insumos`:** cuando suba un insumo clave, todo tu escandallo y precios de delivery se actualizan solos.
- [ ] **Auditar porcionamiento en cocina:** usa balanza digital y cucharas medidoras en proteínas y quesos.
- [ ] **Revisar los platos en ALERTA (> 35% Food Cost):** sube precio 5%–10%, ajusta gramaje de guarnición cara o negocia nuevo proveedor.
"""

GUIA_REPOSTERIA_MD = """# Guía Rápida — Kit de Rentabilidad para Repostería

1. Abre `Rentabilidad_Reposteria_PRO.xlsx`.
2. En **`Insumos_Reposteria`** actualiza el precio de tu harina, mantequilla, huevos, chocolate, cajas y cintas (celdas azules).
3. En **`Cotizador_Tortas_Postres`**, coloca tu tarifa deseada por hora de trabajo en la celda `B11`, las horas reales de horneado/decoración y el margen del negocio (ej. 45%).
4. Usa **`Agenda_Pedidos_Cobros`** para registrar fecha de entrega, anticipo del 50% y saldo pendiente.
"""

PLANTILLAS_WHATSAPP_REP_MD = """# Mensajes Listos para WhatsApp (Repostería y Pastelería)

## 1. Respuesta Cotización + Anticipo
¡Hola [Nombre]! Gracias por escribirnos. Para la fecha que consultas aún tenemos espacio en agenda.
- Producto: [Nombre / Porciones]
- Precio total: [Precio] (incluye caja de presentación y dedicatoria)
- Reserva: Se agenda con el 50% de anticipo ([Anticipo]) y el 50% restante al entregar.
¿Te paso los datos para reservar tu cupo?

## 2. Recordatorio 24h Antes de Entrega
¡Hola [Nombre]! Tu pedido ya está en preparación para mañana a las [Hora]. El saldo pendiente es de [Saldo]. ¡Avísame si coordinas recojo o envío!
"""

GUIA_CONTROL_GASTRO_MD = """# Guía Rápida — Control Financiero Gastronómico PRO

1. Abre `Control_Financiero_Gastro_PRO.xlsx`.
2. En **`Punto_Equilibrio`**, escribe tu alquiler, servicios, nómina fija y ticket promedio para conocer exactamente **cuántos pedidos diarios** necesitas para cubrir costos.
3. Registra tus compras del mes en **`Registro_Compras`**: la hoja **`Flujo_Caja_12M`** suma todo automáticamente por mes usando `SUMIF`.
4. Vigila en **`Dashboard_Financiero`** que tu **Prime Cost** (Alimentos + Nómina) se mantenga debajo del **60%**.
"""

CHECKLIST_CIERRE_MENSUAL_MD = """# Checklist de Cierre Mensual Gastronómico (15 Minutos)

- [ ] Cerrar ventas totales de Salón vs Delivery en `Flujo_Caja_12M`.
- [ ] Verificar que todas las facturas/boletas de insumos estén en `Registro_Compras`.
- [ ] Revisar Food Cost Real (%) y Prime Cost (%) en `Dashboard_Financiero`.
- [ ] Comparar ventas promedio diarias contra la meta mínima de `Punto_Equilibrio`.
"""


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


class BuilderAgent(BaseAgent):
    name = "builder"
    role = "Constructor de Productos y Sitio Web"

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        monetization = self.load_monetization()
        products_cfg = monetization.get("products", [])
        for prod in products_cfg:
            pp = prod.get("paypal_checkout_url", "")
            cp = prod.get("crypto_checkout_url", "")
            prod["configured"] = bool(
                (pp.startswith("http") and "REPLACE_WITH_YOUR_" not in pp)
                or (cp.startswith("http") and "REPLACE_WITH_YOUR_" not in cp)
            )

        catalog_items = self._build_all_products(products_cfg)
        catalog_path = self.data_dir / "products_catalog.json"
        write_json(
            catalog_path,
            {"updated_at": utc_now_iso(), "products": list(catalog_items.values())},
        )

        opps_data = context.get("opportunities") or read_json(self.data_dir / "opportunities.json", {})
        opportunities = opps_data.get("active_opportunities", [])
        built_files = self._build_static_site(opportunities, products_cfg, catalog_items)

        context["catalog"] = catalog_items
        return {
            "status": "ok",
            "summary": f"{len(catalog_items)} kits Pro (.zip + .xlsx con gráficos) y {len(built_files)} archivos web en dist/.",
            "artifacts": [str(catalog_path.relative_to(self.root_dir)), *built_files],
            "metrics": {
                "products_built": len(catalog_items),
                "web_files_built": len(built_files),
            },
        }

    def _build_all_products(self, products_cfg: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
        self.products_dir.mkdir(parents=True, exist_ok=True)
        active_slugs = {p["slug"] for p in products_cfg}
        active_zips = {p["zip_filename"] for p in products_cfg}

        # Limpiar carpetas o ZIPs obsoletos de pivotes anteriores
        for child in self.products_dir.iterdir():
            if child.is_dir() and child.name != "covers" and child.name not in active_slugs:
                shutil.rmtree(child, ignore_errors=True)
            elif child.is_file() and child.suffix == ".zip" and child.name not in active_zips:
                child.unlink()

        specs = {
            "sistema-costeo-recetas-pro": {
                "xlsx": ("Sistema_Costeo_Recetas_PRO.xlsx", build_sistema_costeo_recetas_pro),
                "docs": {
                    "Guia_Rapida_Escandallo.md": GUIA_ESCANDALLO_MD,
                    "Checklist_Compras_y_Merma.md": CONTROL_PROVEEDORES_MD,
                },
            },
            "kit-rentabilidad-reposteria": {
                "xlsx": ("Rentabilidad_Reposteria_PRO.xlsx", build_kit_rentabilidad_reposteria),
                "docs": {
                    "Guia_Rapida_Reposteria.md": GUIA_REPOSTERIA_MD,
                    "Plantillas_WhatsApp_Pedidos.md": PLANTILLAS_WHATSAPP_REP_MD,
                },
            },
            "control-financiero-restaurante": {
                "xlsx": ("Control_Financiero_Gastro_PRO.xlsx", build_control_financiero_restaurante),
                "docs": {
                    "Guia_Control_Financiero.md": GUIA_CONTROL_GASTRO_MD,
                    "Checklist_Cierre_Mensual.md": CHECKLIST_CIERRE_MENSUAL_MD,
                },
            },
        }

        catalog: dict[str, dict[str, Any]] = {}
        for prod in products_cfg:
            slug = prod["slug"]
            spec = specs.get(slug)
            if not spec:
                continue
            folder = self.products_dir / slug
            folder.mkdir(parents=True, exist_ok=True)

            xlsx_name, xlsx_fn = spec["xlsx"]
            xlsx_fn(folder / xlsx_name)

            file_names = [xlsx_name]
            for doc_name, doc_content in spec["docs"].items():
                (folder / doc_name).write_text(doc_content.strip() + "\n", encoding="utf-8")
                file_names.append(doc_name)

            zip_path = self.products_dir / prod["zip_filename"]
            with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for fname in file_names:
                    zf.write(folder / fname, arcname=fname)

            catalog[slug] = {
                "slug": slug,
                "name": prod["name"],
                "price_usd": prod["price_usd"],
                "zip_filename": prod["zip_filename"],
                "zip_path": str(zip_path.relative_to(self.root_dir)),
                "size_bytes": zip_path.stat().st_size,
                "sha256": _sha256_file(zip_path),
                "files": file_names,
                "configured": prod.get("configured", False),
            }
        return catalog

    def _build_static_site(
        self,
        opportunities: list[dict[str, Any]],
        products_cfg: list[dict[str, Any]],
        catalog_items: dict[str, dict[str, Any]],
    ) -> list[str]:
        assets_dir = self.dist_dir / "assets"
        tools_dir = self.dist_dir / "tools"
        store_dir = self.dist_dir / "store"
        for directory in (self.dist_dir, assets_dir, tools_dir, store_dir):
            directory.mkdir(parents=True, exist_ok=True)

        # Limpiar herramientas HTML obsoletas antes de generar las nuevas
        for old_tool in tools_dir.glob("*.html"):
            old_tool.unlink()

        written: list[Path] = []
        settings = self.load_settings()
        base_url = str(settings.get("site_base_url", "")).rstrip("/")

        written.extend(generate_all_covers(self.products_dir / "covers", assets_dir))

        css_path = assets_dir / "styles.css"
        css_path.write_text(STYLES_CSS.strip() + "\n", encoding="utf-8")
        written.append(css_path)

        js_path = assets_dir / "app.js"
        js_path.write_text(build_app_js(products_cfg).strip() + "\n", encoding="utf-8")
        written.append(js_path)

        home_path = self.dist_dir / "index.html"
        home_path.write_text(render_home_page(opportunities, products_cfg, base_url=base_url), encoding="utf-8")
        written.append(home_path)

        store_path = store_dir / "index.html"
        store_path.write_text(render_store_page(products_cfg, catalog_items, base_url=base_url), encoding="utf-8")
        written.append(store_path)

        products_by_slug = {p["slug"]: p for p in products_cfg}
        for tool_slug, html_text in render_tool_pages(products_by_slug, base_url=base_url).items():
            t_path = tools_dir / f"{tool_slug}.html"
            t_path.write_text(html_text, encoding="utf-8")
            written.append(t_path)

        verif_file = str(settings.get("google_site_verification_file", "")).strip()
        if verif_file:
            verif_path = self.dist_dir / verif_file
            verif_path.write_text(f"google-site-verification: {verif_file}\n", encoding="utf-8")
            written.append(verif_path)

        indexnow_key = str(settings.get("indexnow_key", "")).strip()
        if indexnow_key:
            key_path = self.dist_dir / f"{indexnow_key}.txt"
            key_path.write_text(f"{indexnow_key}\n", encoding="utf-8")
            written.append(key_path)

        return [str(p.relative_to(self.root_dir)) for p in written]
