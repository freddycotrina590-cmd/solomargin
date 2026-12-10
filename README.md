# SoloMargin — Multi-Agent Digital Assets & Treasury System ($0 Bootstrapping)

Sistema multi-agente modular en Python que investiga oportunidades SEO para freelancers, construye micro-herramientas web gratuitas, empaqueta kits digitales Pro (`.xlsx` con fórmulas reales + plantillas `.md` en `.zip`), redacta guías SEO y materiales de distribución orgánica, audita la calidad técnica y controla ingresos PayPal/Cripto con una escalera de reinversión por hitos.

## Arquitectura de los 5 Agentes (`agents/`)
1. `ResearcherAgent` (`agents/researcher.py`) — Valida pares *Herramienta Gratuita -> Producto Pro* y mantiene `data/opportunities.json`.
2. `BuilderAgent` (`agents/builder.py` + `agents/xlsx_builder.py` + `agents/web_assets.py`) — Genera los 3 `.zip` en `products/` y todo el sitio estático en `dist/`.
3. `CopywriterSEOAgent` (`agents/copywriter_seo.py`) — Genera 3 artículos SEO, `sitemap.xml`, `robots.txt` y copys orgánicos en `distribution/`.
4. `QAPublisherAgent` (`agents/qa_publisher.py`) — Verifica HTML, tags SEO, enlaces internos rotos, integridad de `.zip` y fórmulas en `.xlsx` (`data/qa_report.json`).
5. `TreasuryAgent` (`agents/treasury.py`) — Administra `data/sales_ledger.json` (separando ventas reales de simuladas), sincronización opcional solo lectura y `data/reinvestment_plan.json`.

## Comandos Principales
```powershell
# Ejecutar ciclo completo de los 5 agentes
.\.venv\Scripts\python orchestrator.py --mode full

# Reconstruir productos, sitio web, SEO y QA
.\.venv\Scripts\python orchestrator.py --mode build

# Evaluar tesorería y reinversión
.\.venv\Scripts\python orchestrator.py --mode treasury

# Simular venta de prueba (no afecta datos reales)
.\.venv\Scripts\python orchestrator.py --record-sale --product freelance-pricing-os --channel paypal --amount 19 --simulated

# Limpiar simulación
.\.venv\Scripts\python orchestrator.py --reset-simulation

# Iniciar panel local + vista previa del sitio
.\.venv\Scripts\python dashboard_server.py

# Ejecutar suite de pruebas
.\.venv\Scripts\python -m unittest discover -s tests -v
```
