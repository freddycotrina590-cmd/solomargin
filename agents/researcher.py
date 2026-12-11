"""Agent 1: Investigador de Oportunidades para MargenChef (Gastronomía, Delivery y Repostería LATAM)."""

from __future__ import annotations

from typing import Any

from .base import BaseAgent, read_json, utc_now_iso, write_json

DEFAULT_OPPORTUNITIES = [
    {
        "tool_slug": "calculadora-costo-receta-precio-venta",
        "title": "Calculadora de Costo de Receta y Precio de Venta",
        "primary_keyword": "calculadora costo receta y precio venta",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 8400,
        "opportunity_score": 95,
        "target_product_slug": "sistema-costeo-recetas-pro",
        "conversion_angle": "Calcula el costo real de tus ingredientes con merma, el Food Cost % y el precio rentable por porción.",
        "status": "published",
    },
    {
        "tool_slug": "calculadora-comisiones-rappi-pedidosya-ubereats",
        "title": "Calculadora de Precios para Rappi, PedidosYa y Uber Eats",
        "primary_keyword": "calculadora comision rappi pedidosya uber eats",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 9600,
        "opportunity_score": 96,
        "target_product_slug": "sistema-costeo-recetas-pro",
        "conversion_angle": "Descubre a qué precio debes vender en apps de delivery para conservar exactamente la misma ganancia que en salón.",
        "status": "published",
    },
    {
        "tool_slug": "calculadora-merma-rendimiento-alimentos",
        "title": "Calculadora de Merma y Rendimiento en Cocina",
        "primary_keyword": "calculadora merma alimentos rendimiento cocina",
        "search_intent": "problem-solving",
        "estimated_monthly_searches": 4800,
        "opportunity_score": 90,
        "target_product_slug": "sistema-costeo-recetas-pro",
        "conversion_angle": "Convierte el peso bruto comprado en costo real por kilo limpio después de limpiar carnes, frutas o vegetales.",
        "status": "published",
    },
    {
        "tool_slug": "calculadora-punto-equilibrio-restaurante",
        "title": "Calculadora de Punto de Equilibrio para Restaurantes",
        "primary_keyword": "punto de equilibrio restaurante calculadora",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 6200,
        "opportunity_score": 92,
        "target_product_slug": "control-financiero-restaurante",
        "conversion_angle": "Calcula cuántas ventas y clientes diarios necesitas para cubrir alquiler, nómina y servicios sin perder dinero.",
        "status": "published",
    },
    {
        "tool_slug": "calculadora-precios-pasteleria-reposteria",
        "title": "Calculadora de Precios para Tortas y Repostería",
        "primary_keyword": "calculadora precios reposteria pasteleria tortas",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 11200,
        "opportunity_score": 97,
        "target_product_slug": "kit-rentabilidad-reposteria",
        "conversion_angle": "Incluye insumos, empaque, horno/gas y tus horas de trabajo — más cotización lista para copiar a WhatsApp.",
        "status": "published",
    },
    {
        "tool_slug": "calculadora-prime-cost-restaurante",
        "title": "Calculadora de Prime Cost (Alimentos + Personal)",
        "primary_keyword": "prime cost restaurante calculadora",
        "search_intent": "problem-solving",
        "estimated_monthly_searches": 3400,
        "opportunity_score": 88,
        "target_product_slug": "control-financiero-restaurante",
        "conversion_angle": "Mide tu indicador clave gastronómico y verifica al instante si tu operación está debajo del límite sano del 60%.",
        "status": "published",
    },
    {
        "tool_slug": "calculadora-rentabilidad-menu-platos",
        "title": "Calculadora de Ingeniería de Menú (Matriz de Platos)",
        "primary_keyword": "ingenieria de menu matriz rentabilidad platos",
        "search_intent": "problem-solving",
        "estimated_monthly_searches": 3900,
        "opportunity_score": 89,
        "target_product_slug": "sistema-costeo-recetas-pro",
        "conversion_angle": "Clasifica cada plato como Estrella, Caballito, Rompecabezas o Perro según su margen y popularidad.",
        "status": "published",
    },
    {
        "tool_slug": "calculadora-margen-ganancia-bebidas-cafe",
        "title": "Calculadora de Costo y Margen para Café y Bebidas",
        "primary_keyword": "calculadora costo margen cafeteria bebidas",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 4500,
        "opportunity_score": 91,
        "target_product_slug": "control-financiero-restaurante",
        "conversion_angle": "Calcula el costo real por vaso incluyendo grano, leche, jarabes, vaso, tapa y sorbete.",
        "status": "published",
    },
]

DEFAULT_BACKLOG = [
    {
        "tool_slug": "calculadora-desperdicio-mensual-cocina",
        "title": "Calculadora de Pérdida Mensual por Desperdicio en Cocina",
        "primary_keyword": "desperdicio alimentos restaurante costo",
        "opportunity_score": 84,
        "target_product_slug": "control-financiero-restaurante",
        "status": "backlog",
    },
    {
        "tool_slug": "calculadora-precio-menu-ejecutivo-almuerzo",
        "title": "Calculadora de Rentabilidad para Menú Ejecutivo / Almuerzos",
        "primary_keyword": "costo menu ejecutivo restaurante",
        "opportunity_score": 86,
        "target_product_slug": "sistema-costeo-recetas-pro",
        "status": "backlog",
    },
    {
        "tool_slug": "calculadora-combo-box-desayunos-regalo",
        "title": "Cotizador de Boxes de Desayuno y Mesas Dulces",
        "primary_keyword": "como calcular precio box desayuno",
        "opportunity_score": 88,
        "target_product_slug": "kit-rentabilidad-reposteria",
        "status": "backlog",
    },
]


class ResearcherAgent(BaseAgent):
    name = "researcher"
    role = "Investigador de Oportunidades"

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        out_path = self.data_dir / "opportunities.json"
        existing = read_json(out_path, {})

        active_slugs = {o["tool_slug"] for o in DEFAULT_OPPORTUNITIES}
        old_niche = existing.get("niche", "")
        raw_backlog = existing.get("backlog", DEFAULT_BACKLOG) if old_niche == "gastronomia-reposteria-delivery-latam" else DEFAULT_BACKLOG
        backlog = [
            b for b in raw_backlog
            if isinstance(b, dict) and b.get("tool_slug") not in active_slugs
        ] or list(DEFAULT_BACKLOG)

        if self.llm.is_ai_enabled():
            prompt = (
                "Return JSON with key 'ideas': array of 2 calculator ideas in Spanish for restaurants/bakeries "
                "with keys tool_slug, title, primary_keyword, opportunity_score (70-95), target_product_slug "
                "(one of sistema-costeo-recetas-pro, kit-rentabilidad-reposteria, control-financiero-restaurante)."
            )
            ai_res = self.llm.generate_json(prompt, fallback={})
            for item in ai_res.get("ideas", []):
                if isinstance(item, dict) and item.get("tool_slug"):
                    slugs = {b.get("tool_slug") for b in backlog}
                    if item["tool_slug"] not in slugs and item["tool_slug"] not in active_slugs:
                        item["status"] = "backlog"
                        backlog.append(item)

        payload = {
            "updated_at": utc_now_iso(),
            "niche": self.load_settings().get("niche", "gastronomia-reposteria-delivery-latam"),
            "llm_mode": self.llm.provider if self.llm.is_ai_enabled() else "deterministic",
            "active_opportunities": DEFAULT_OPPORTUNITIES,
            "backlog": backlog,
        }
        write_json(out_path, payload)
        context["opportunities"] = payload

        return {
            "status": "ok",
            "summary": f"{len(DEFAULT_OPPORTUNITIES)} calculadoras gastronómicas activas + {len(backlog)} en backlog.",
            "artifacts": [str(out_path.relative_to(self.root_dir))],
            "metrics": {
                "active_opportunities": len(DEFAULT_OPPORTUNITIES),
                "backlog_ideas": len(backlog),
                "llm_mode": payload["llm_mode"],
            },
        }
