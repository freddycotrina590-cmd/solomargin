"""Agent 2: Builder Agent — builds Pro .zip digital products and the public static website."""

from __future__ import annotations

import hashlib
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
    build_freelance_pricing_os,
    build_retainer_profit_kit,
    build_tax_runway_tracker,
)

PROPOSAL_TEMPLATE_MD = """# Winning 3-Tier Client Proposal Template

## 1. Executive Summary
Hi **[Client Name]**,
Based on our discussion, your primary goal is to **[state measurable business outcome]** within **[timeframe]** without **[key risk or bottleneck]**.

## 2. Choose Your Engagement Tier
| Option | Scope Included | Timeline | Investment |
| :--- | :--- | :--- | :--- |
| **Tier 1: Essentials** | Core deliverable only | 2 weeks | **$[Tier 1]** |
| **Tier 2: Recommended** | Core deliverable + QA + Documentation | 3 weeks | **$[Tier 2]** |
| **Tier 3: VIP Priority** | Full scope + expedited delivery + 30-day support | 2 weeks | **$[Tier 3]** |

## 3. Payment & Scope Protection Terms
- **Payment Schedule:** 50% deposit upon kickoff, 50% upon final delivery (or Net-7).
- **Revisions:** Up to 2 consolidated rounds included within original scope.
- **Out-of-Scope Requests:** Quoted separately via a 1-page Change Order before work begins.
"""

RATE_INCREASE_SCRIPTS_MD = """# Rate Increase Email Scripts (Ready to Copy)

## Script A: Loyal Retainer Client (30-Day Notice)
Subject: Quick update on [Company Name] support & Q[X] rates

Hi [Client Name],
Thank you for trusting me with [project/area] over the past [months/years].
Starting [Effective Date], my standard rate for new and renewing engagements will move from $[Old] to $[New].
Because you are a current partner, I am honoring your current rate through [Grace Date]. Let me know if you want to lock in a 3-month or 6-month block before then.
Best,
[Your Name]

## Script B: Returning Project Client
Subject: Availability & updated 2026 project rates

Hi [Client Name],
Great to hear from you! I would love to help with [Project].
Since our last project, I have expanded my delivery toolkit and my current project rate starts at $[New]. Attached is a 3-tier quote so you can pick the option that fits your timeline best.
Best,
[Your Name]
"""

QUICKSTART_PRICING_MD = """# Freelance Pricing OS — QuickStart Guide

1. Open `Freelance_Pricing_OS.xlsx`.
2. On **Rate Calculator**, edit ONLY the blue cells (Target Income, Expenses, Tax Rate, Working Weeks, Billable Hours, Margin Buffer).
3. Green cells automatically compute your **Break-Even Floor**, **Recommended Hourly Rate**, and **Day Rate**.
4. Switch to **3-Tier Quote Builder** to enter deliverable hours and risk buffer; send the resulting Tier 1 / Tier 2 / Tier 3 numbers using `Proposal_Template.md`.
"""

RETAINER_CHECKLIST_MD = """# Retainer Agreement & Boundary Checklist

- [ ] **Fixed Monthly Hours Cap:** Define exact hours included per billing cycle.
- [ ] **Use-It-Or-Lose-It / Max Rollover:** Cap unused hour rollover (recommended: 0% or max 10% for 30 days).
- [ ] **Response SLA:** Specify business hours and turnaround time (e.g., 24-48 business hours).
- [ ] **Overage Rate:** State exact hourly rate for work beyond the monthly cap (always standard rate, never discounted).
- [ ] **30-Day Cancellation Notice:** Protects cash flow predictability for both parties.
"""

CHANGE_ORDER_MD = """# 1-Page Scope Change Order Template

**Project:** [Project Name]
**Original Scope Reference:** Proposal dated [Date]
**Requested Addition:** [Describe new feature / deliverable]

- **Additional Hours Estimated:** [X] hours
- **Additional Investment:** $[Amount]
- **Schedule Impact:** +[Y] business days

Reply **"Approved"** to confirm and add this item to the next invoice milestone.
"""

TAX_CHECKLIST_MD = """# Quarterly Tax & Cash Runway Checklist

- [ ] Transfer **[Tax Rate %]** of every client payment immediately into a separate Tax Savings account.
- [ ] Log every deductible software, hardware, and contractor receipt in `Tax_Runway_Tracker.xlsx` -> `Monthly Ledger`.
- [ ] Review **6-Month Emergency Fund Target** on the `12-Month Runway` tab before lowering rates or taking on low-margin work.
- [ ] Keep at least 3–6 months of minimum personal + business burn liquid.
"""

INVOICE_SCRIPTS_MD = """# Overdue Invoice Follow-Up Scripts

## Day +3 (Friendly)
Subject: Quick check-in on Invoice #[Num]
Hi [Name], just making sure Invoice #[Num] for $[Amount] landed safely in accounts payable. Let me know if you need a copy!

## Day +14 (Firm)
Subject: Overdue Notice: Invoice #[Num] ($[Amount])
Hi [Name], Invoice #[Num] is now 14 days past due. Per our terms, a late fee applies after [Grace] days. Please confirm the payment date within 48 hours.

## Day +30 (Pause Notice)
Subject: Action Required — Work Pause on [Project]
Hi [Name], Invoice #[Num] remains unpaid after 30 days. Ongoing work is paused until the updated balance of $[Total] is cleared.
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
            "summary": f"{len(catalog_items)} kits Pro (.zip + .xlsx) y {len(built_files)} archivos web generados en dist/.",
            "artifacts": [str(catalog_path.relative_to(self.root_dir)), *built_files],
            "metrics": {
                "products_built": len(catalog_items),
                "web_files_built": len(built_files),
            },
        }

    def _build_all_products(self, products_cfg: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
        self.products_dir.mkdir(parents=True, exist_ok=True)
        specs = {
            "freelance-pricing-os": {
                "xlsx": ("Freelance_Pricing_OS.xlsx", build_freelance_pricing_os),
                "docs": {
                    "Proposal_Template.md": PROPOSAL_TEMPLATE_MD,
                    "Rate_Increase_Email_Scripts.md": RATE_INCREASE_SCRIPTS_MD,
                    "QuickStart_Guide.md": QUICKSTART_PRICING_MD,
                },
            },
            "retainer-profit-kit": {
                "xlsx": ("Retainer_Profit_Workbook.xlsx", build_retainer_profit_kit),
                "docs": {
                    "Retainer_Agreement_Checklist.md": RETAINER_CHECKLIST_MD,
                    "Change_Order_Template.md": CHANGE_ORDER_MD,
                },
            },
            "solopreneur-tax-runway": {
                "xlsx": ("Tax_Runway_Tracker.xlsx", build_tax_runway_tracker),
                "docs": {
                    "Quarterly_Tax_Checklist.md": TAX_CHECKLIST_MD,
                    "Invoice_Followup_Scripts.md": INVOICE_SCRIPTS_MD,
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
