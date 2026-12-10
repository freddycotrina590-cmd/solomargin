"""Agent 1: Opportunity Researcher for SoloMargin ($0 SEO tool -> Pro kit pairs)."""

from __future__ import annotations

from typing import Any

from .base import BaseAgent, read_json, utc_now_iso, write_json

DEFAULT_OPPORTUNITIES = [
    {
        "tool_slug": "freelance-hourly-rate-calculator",
        "title": "Freelance Hourly Rate Calculator",
        "primary_keyword": "freelance hourly rate calculator",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 14800,
        "opportunity_score": 94,
        "target_product_slug": "freelance-pricing-os",
        "conversion_angle": "Turn your target hourly rate into winning 3-tier proposals and annual profit plans.",
        "status": "published",
    },
    {
        "tool_slug": "project-quote-margin-calculator",
        "title": "Project Quote & Margin Calculator",
        "primary_keyword": "freelance project quote calculator",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 6400,
        "opportunity_score": 91,
        "target_product_slug": "retainer-profit-kit",
        "conversion_angle": "Protect project margins from scope creep with pre-built Excel quote and change-order templates.",
        "status": "published",
    },
    {
        "tool_slug": "retainer-pricing-calculator",
        "title": "Monthly Retainer Pricing Calculator",
        "primary_keyword": "retainer pricing calculator",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 4900,
        "opportunity_score": 89,
        "target_product_slug": "retainer-profit-kit",
        "conversion_angle": "Package recurring client retainers with clear hour caps and automatic overage pricing.",
        "status": "published",
    },
    {
        "tool_slug": "freelance-tax-runway-calculator",
        "title": "Freelance Tax Reserve & Runway Calculator",
        "primary_keyword": "freelance tax and runway calculator",
        "search_intent": "problem-solving",
        "estimated_monthly_searches": 8100,
        "opportunity_score": 88,
        "target_product_slug": "solopreneur-tax-runway",
        "conversion_angle": "Track every invoice, quarterly tax reserve, and 12-month cash runway in one automated workbook.",
        "status": "published",
    },
    {
        "tool_slug": "late-fee-invoice-calculator",
        "title": "Late Invoice Fee & Follow-Up Calculator",
        "primary_keyword": "late invoice fee calculator",
        "search_intent": "urgent-problem",
        "estimated_monthly_searches": 9200,
        "opportunity_score": 90,
        "target_product_slug": "freelance-pricing-os",
        "conversion_angle": "Stop chasing unpaid invoices manually—upgrade your full pricing, billing, and follow-up system.",
        "status": "published",
    },
    {
        "tool_slug": "day-rate-to-salary-converter",
        "title": "Consultant Day Rate to Full-Time Salary Converter",
        "primary_keyword": "day rate to salary calculator",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 11200,
        "opportunity_score": 87,
        "target_product_slug": "freelance-pricing-os",
        "conversion_angle": "Compare independent day rates vs W-2/salaried offers after taxes, PTO, and benefits.",
        "status": "published",
    },
    {
        "tool_slug": "agency-utilization-rate-calculator",
        "title": "Solo Studio Utilization & Capacity Calculator",
        "primary_keyword": "billable utilization rate calculator",
        "search_intent": "problem-solving",
        "estimated_monthly_searches": 5300,
        "opportunity_score": 85,
        "target_product_slug": "retainer-profit-kit",
        "conversion_angle": "Discover your true monthly billable capacity before overbooking clients or burning out.",
        "status": "published",
    },
    {
        "tool_slug": "client-discount-break-even-calculator",
        "title": "Client Discount vs Margin Break-Even Calculator",
        "primary_keyword": "discount margin break-even calculator",
        "search_intent": "high-commercial",
        "estimated_monthly_searches": 4400,
        "opportunity_score": 84,
        "target_product_slug": "freelance-pricing-os",
        "conversion_angle": "See how much extra work a 15% client discount forces you to deliver just to make the same profit.",
        "status": "published",
    },
]

DEFAULT_BACKLOG = [
    {
        "tool_slug": "contractor-vs-employee-cost-calculator",
        "title": "Contractor vs Full-Time Employee Cost Calculator",
        "primary_keyword": "contractor vs employee cost calculator",
        "opportunity_score": 83,
        "target_product_slug": "retainer-profit-kit",
        "status": "backlog",
    },
    {
        "tool_slug": "saas-mrr-freelance-bridge-calculator",
        "title": "Freelance-to-Retainer MRR Stability Calculator",
        "primary_keyword": "freelance recurring revenue calculator",
        "opportunity_score": 81,
        "target_product_slug": "retainer-profit-kit",
        "status": "backlog",
    },
    {
        "tool_slug": "quarterly-estimated-tax-penalty-estimator",
        "title": "Self-Employment Tax Safe-Harbor Estimator",
        "primary_keyword": "quarterly tax safe harbor calculator",
        "opportunity_score": 80,
        "target_product_slug": "solopreneur-tax-runway",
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
        backlog = [
            b for b in existing.get("backlog", DEFAULT_BACKLOG)
            if isinstance(b, dict) and b.get("tool_slug") not in active_slugs
        ]
        if not backlog:
            backlog = list(DEFAULT_BACKLOG)
        if self.llm.is_ai_enabled():
            prompt = (
                "Return JSON with key 'ideas': array of 2 micro-calculator ideas for freelancers "
                "with keys tool_slug, title, primary_keyword, opportunity_score (70-95), target_product_slug "
                "(one of freelance-pricing-os, retainer-profit-kit, solopreneur-tax-runway)."
            )
            ai_res = self.llm.generate_json(prompt, fallback={})
            for item in ai_res.get("ideas", []):
                if isinstance(item, dict) and item.get("tool_slug"):
                    slugs = {b.get("tool_slug") for b in backlog}
                    if item["tool_slug"] not in slugs:
                        item["status"] = "backlog"
                        backlog.append(item)

        payload = {
            "updated_at": utc_now_iso(),
            "niche": self.load_settings().get("niche", "freelancers-solopreneurs"),
            "llm_mode": self.llm.provider if self.llm.is_ai_enabled() else "deterministic",
            "active_opportunities": DEFAULT_OPPORTUNITIES,
            "backlog": backlog,
        }
        write_json(out_path, payload)
        context["opportunities"] = payload

        return {
            "status": "ok",
            "summary": f"{len(DEFAULT_OPPORTUNITIES)} herramientas activas validadas + {len(backlog)} en backlog.",
            "artifacts": [str(out_path.relative_to(self.root_dir))],
            "metrics": {
                "active_opportunities": len(DEFAULT_OPPORTUNITIES),
                "backlog_ideas": len(backlog),
                "llm_mode": payload["llm_mode"],
            },
        }
