"""Agent 5: Treasury & Reinvestment Agent — tracks PayPal/Crypto revenue and reinvestment ladder."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
import uuid
from typing import Any

from .base import BaseAgent, read_json, utc_now_iso, write_json


class TreasuryAgent(BaseAgent):
    name = "treasury"
    role = "Tesorería y Reinversión"

    def _ledger_path(self):
        return self.data_dir / "sales_ledger.json"

    def load_ledger(self) -> dict[str, Any]:
        default_ledger = {
            "updated_at": utc_now_iso(),
            "currency": "USD",
            "real_sales": [],
            "simulated_sales": [],
            "synced_external_ids": [],
        }
        data = read_json(self._ledger_path(), default_ledger)
        data.setdefault("real_sales", [])
        data.setdefault("simulated_sales", [])
        data.setdefault("synced_external_ids", [])
        return data

    def record_sale(
        self,
        product_slug: str,
        channel: str,
        gross_usd: float,
        simulated: bool = False,
        external_id: str | None = None,
    ) -> dict[str, Any]:
        channel = channel.lower().strip()
        if channel not in ("paypal", "crypto"):
            raise ValueError("Channel must be 'paypal' or 'crypto'")

        monetization = self.load_monetization()
        fee_cfg = monetization.get("estimated_fees", {}).get(channel, {})
        fee_usd = round(gross_usd * float(fee_cfg.get("percent", 0.0)) + float(fee_cfg.get("fixed_usd", 0.0)), 2)
        net_usd = round(max(0.0, gross_usd - fee_usd), 2)

        entry = {
            "id": external_id or str(uuid.uuid4())[:8],
            "timestamp": utc_now_iso(),
            "product_slug": product_slug,
            "channel": channel,
            "gross_usd": round(gross_usd, 2),
            "fee_usd": fee_usd,
            "net_usd": net_usd,
            "simulated": simulated,
        }

        ledger = self.load_ledger()
        if simulated:
            ledger["simulated_sales"].append(entry)
        else:
            if external_id and external_id in ledger["synced_external_ids"]:
                return entry
            ledger["real_sales"].append(entry)
            if external_id:
                ledger["synced_external_ids"].append(external_id)

        ledger["updated_at"] = utc_now_iso()
        write_json(self._ledger_path(), ledger)
        return entry

    def reset_simulation(self) -> None:
        ledger = self.load_ledger()
        ledger["simulated_sales"] = []
        ledger["updated_at"] = utc_now_iso()
        write_json(self._ledger_path(), ledger)

    def _sync_readonly_apis(self) -> list[str]:
        """Optionally sync read-only sales if GUMROAD_ACCESS_TOKEN or NOWPAYMENTS_API_KEY is configured."""
        notes: list[str] = []
        gumroad_token = os.getenv("GUMROAD_ACCESS_TOKEN", "").strip()
        if gumroad_token:
            try:
                req = urllib.request.Request(
                    f"https://api.gumroad.com/v2/sales?access_token={gumroad_token}",
                    method="GET",
                )
                with urllib.request.urlopen(req, timeout=12) as resp:
                    payload = json.loads(resp.read().decode("utf-8"))
                count = 0
                for sale in payload.get("sales", []):
                    ext_id = f"gumroad:{sale.get('id')}"
                    price_usd = float(sale.get("price", 0)) / 100.0
                    slug = sale.get("product_permalink", "freelance-pricing-os")
                    self.record_sale(slug, "paypal", price_usd, simulated=False, external_id=ext_id)
                    count += 1
                notes.append(f"Gumroad read-only sync checked ({count} records).")
            except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as exc:
                notes.append(f"Gumroad sync skipped: {exc}")

        now_key = os.getenv("NOWPAYMENTS_API_KEY", "").strip()
        if now_key:
            try:
                req = urllib.request.Request(
                    "https://api.nowpayments.io/v1/payment/?limit=20&page=0",
                    headers={"x-api-key": now_key},
                    method="GET",
                )
                with urllib.request.urlopen(req, timeout=12) as resp:
                    payload = json.loads(resp.read().decode("utf-8"))
                count = 0
                for p in payload.get("data", []):
                    if p.get("payment_status") == "finished":
                        ext_id = f"nowpay:{p.get('payment_id')}"
                        amount = float(p.get("price_amount", 0))
                        self.record_sale("freelance-pricing-os", "crypto", amount, simulated=False, external_id=ext_id)
                        count += 1
                notes.append(f"NOWPayments read-only sync checked ({count} finished).")
            except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as exc:
                notes.append(f"NOWPayments sync skipped: {exc}")
        return notes

    def _summarize_sales(self, sales: list[dict[str, Any]], reinvest_ratio: float) -> dict[str, Any]:
        gross = round(sum(float(s.get("gross_usd", 0)) for s in sales), 2)
        fees = round(sum(float(s.get("fee_usd", 0)) for s in sales), 2)
        net = round(sum(float(s.get("net_usd", 0)) for s in sales), 2)
        paypal_net = round(sum(float(s.get("net_usd", 0)) for s in sales if s.get("channel") == "paypal"), 2)
        crypto_net = round(sum(float(s.get("net_usd", 0)) for s in sales if s.get("channel") == "crypto"), 2)
        reinvestment_fund = round(net * reinvest_ratio, 2)
        owner_payout = round(net - reinvestment_fund, 2)
        return {
            "count": len(sales),
            "gross_usd": gross,
            "fees_usd": fees,
            "net_usd": net,
            "paypal_net_usd": paypal_net,
            "crypto_net_usd": crypto_net,
            "reinvestment_fund_usd": reinvestment_fund,
            "owner_payout_usd": owner_payout,
        }

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        sync_notes = self._sync_readonly_apis()
        ledger = self.load_ledger()
        if not self._ledger_path().exists():
            write_json(self._ledger_path(), ledger)

        monetization = self.load_monetization()
        reinvest_ratio = float(monetization.get("reinvestment_ratio", 0.70))
        ladder = monetization.get("reinvestment_ladder", [])

        real_summary = self._summarize_sales(ledger["real_sales"], reinvest_ratio)
        sim_summary = self._summarize_sales(ledger["simulated_sales"], reinvest_ratio)
        combined_sales = ledger["real_sales"] + ledger["simulated_sales"]
        combined_summary = self._summarize_sales(combined_sales, reinvest_ratio)

        # Escalera se evalúa sobre ingresos reales (y se muestra también proyección con simulación)
        real_fund = real_summary["reinvestment_fund_usd"]
        sim_plus_real_fund = combined_summary["reinvestment_fund_usd"]

        def evaluate_ladder(fund_usd: float) -> dict[str, Any]:
            current_level = 0
            unlocked = []
            next_milestone = None
            for step in ladder:
                threshold = float(step.get("threshold_usd", 0))
                is_unlocked = fund_usd >= threshold
                if is_unlocked:
                    current_level = int(step.get("level", 0))
                    unlocked.append(step)
                elif next_milestone is None:
                    next_milestone = {
                        **step,
                        "remaining_usd": round(max(0.0, threshold - fund_usd), 2),
                    }
            return {
                "current_level": current_level,
                "unlocked_steps": unlocked,
                "next_milestone": next_milestone,
            }

        real_eval = evaluate_ladder(real_fund)
        sim_eval = evaluate_ladder(sim_plus_real_fund)

        plan_payload = {
            "updated_at": utc_now_iso(),
            "safety_policy": "Los agentes calculan y proponen reinversiones automáticamente, pero nunca gastan dinero real sin confirmación humana.",
            "reinvestment_ratio": reinvest_ratio,
            "real_totals": real_summary,
            "simulated_totals": sim_summary,
            "combined_preview_totals": combined_summary,
            "real_ladder": real_eval,
            "preview_ladder_with_simulation": sim_eval,
            "sync_notes": sync_notes,
        }
        plan_path = self.data_dir / "reinvestment_plan.json"
        write_json(plan_path, plan_payload)
        context["reinvestment_plan"] = plan_payload

        return {
            "status": "ok",
            "summary": (
                f"Real neto: ${real_summary['net_usd']:.2f} (Fondo reinversión: ${real_fund:.2f}, Nivel {real_eval['current_level']}). "
                f"Simulado: ${sim_summary['net_usd']:.2f}."
            ),
            "artifacts": [
                str(self._ledger_path().relative_to(self.root_dir)),
                str(plan_path.relative_to(self.root_dir)),
            ],
            "metrics": {
                "real_net_usd": real_summary["net_usd"],
                "real_reinvestment_fund_usd": real_fund,
                "real_level": real_eval["current_level"],
                "simulated_net_usd": sim_summary["net_usd"],
            },
        }
