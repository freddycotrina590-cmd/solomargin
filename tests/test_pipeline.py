"""End-to-end verification tests for the MargenChef 7-agent pipeline."""

from __future__ import annotations

import io
import json
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

from openpyxl import load_workbook

from agents import TreasuryAgent
from agents.git_deployer import find_git_executable
from orchestrator import run_pipeline

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class MargenChefPipelineTests(unittest.TestCase):
    def test_full_pipeline_generates_valid_web_and_excel_products(self) -> None:
        summary = run_pipeline("full", PROJECT_ROOT)
        self.assertEqual(summary["overall_status"], "ok")
        self.assertEqual(len(summary["agents"]), 7)

        qa_report = json.loads((PROJECT_ROOT / "data" / "qa_report.json").read_text(encoding="utf-8"))
        self.assertEqual(qa_report["status"], "PASS")
        self.assertEqual(qa_report["broken_links"], [])
        self.assertEqual(qa_report["seo_issues"], [])
        self.assertEqual(qa_report["tools_count"], 8)
        self.assertEqual(qa_report["blog_articles_count"], 5)
        self.assertEqual(qa_report["verified_zips"], 3)
        self.assertGreater(qa_report["verified_excel_formulas"], 50)
        self.assertGreaterEqual(qa_report["verified_excel_charts"], 5)

        for required in [
            PROJECT_ROOT / "dist" / "index.html",
            PROJECT_ROOT / "dist" / "store" / "index.html",
            PROJECT_ROOT / "dist" / "blog" / "index.html",
            PROJECT_ROOT / "dist" / "sitemap.xml",
            PROJECT_ROOT / "dist" / "robots.txt",
            PROJECT_ROOT / "dist" / "feed.xml",
            PROJECT_ROOT / "dist" / "8f4b9c2e7a1d4f60b3c5e8a9d2f17c40.txt",
            PROJECT_ROOT / "dist" / "assets" / "og-cover.png",
            PROJECT_ROOT / "products" / "covers" / "sistema-costeo-recetas-pro-cover.png",
            PROJECT_ROOT / "products" / "covers" / "kit-rentabilidad-reposteria-cover.png",
            PROJECT_ROOT / "products" / "covers" / "control-financiero-restaurante-cover.png",
            PROJECT_ROOT / "data" / "distribution_state.json",
        ]:
            self.assertTrue(required.exists(), f"Missing {required}")

        feed_xml = (PROJECT_ROOT / "dist" / "feed.xml").read_text(encoding="utf-8")
        self.assertIn("<rss", feed_xml)
        self.assertIn("<item>", feed_xml)
        self.assertIn("MargenChef", feed_xml)

        dist_state = json.loads((PROJECT_ROOT / "data" / "distribution_state.json").read_text(encoding="utf-8"))
        self.assertEqual(dist_state["indexnow"]["status"], "dry-run")
        self.assertIsNotNone(find_git_executable())

        home_html = (PROJECT_ROOT / "dist" / "index.html").read_text(encoding="utf-8")
        self.assertIn("MargenChef", home_html)
        self.assertIn("global-currency", home_html)
        self.assertNotIn("SoloMargin", home_html)
        self.assertNotIn("Freelance Pricing OS", home_html)

        store_html = (PROJECT_ROOT / "dist" / "store" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Comprar ahora", store_html)
        self.assertIn("excel-preview", store_html)
        self.assertNotIn("Setup Pending", store_html)
        self.assertNotIn("Pagar con Cripto", store_html)

        tool_html = (PROJECT_ROOT / "dist" / "tools" / "calculadora-comisiones-rappi-pedidosya-ubereats.html").read_text(encoding="utf-8")
        self.assertIn("application/ld+json", tool_html)
        self.assertIn("FAQPage", tool_html)
        self.assertIn("sticky-cta", tool_html)
        self.assertIn("global-currency", tool_html)

        for zip_name in [
            "sistema-costeo-recetas-pro.zip",
            "kit-rentabilidad-reposteria.zip",
            "control-financiero-restaurante.zip",
        ]:
            zpath = PROJECT_ROOT / "products" / zip_name
            self.assertTrue(zpath.exists(), f"Missing {zpath}")
            with zipfile.ZipFile(zpath, "r") as zf:
                xlsx_names = [n for n in zf.namelist() if n.endswith(".xlsx")]
                self.assertEqual(len(xlsx_names), 1)
                wb = load_workbook(io.BytesIO(zf.read(xlsx_names[0])), data_only=False)
                self.assertGreaterEqual(len(wb.worksheets), 4)
                charts_count = sum(len(getattr(ws, "_charts", [])) for ws in wb.worksheets)
                self.assertGreaterEqual(charts_count, 1)
                formulas = [
                    val
                    for ws in wb.worksheets
                    for row in ws.iter_rows(values_only=True)
                    for val in row
                    if isinstance(val, str) and val.startswith("=")
                ]
                self.assertGreater(len(formulas), 15)

    def test_treasury_ladder_and_simulation_isolation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            shutil.copytree(PROJECT_ROOT / "config", tmp_root / "config")
            (tmp_root / "data" / "runs").mkdir(parents=True, exist_ok=True)

            agent = TreasuryAgent(tmp_root)
            agent.record_sale("sistema-costeo-recetas-pro", "paypal", 25.0, simulated=True)
            rep_sim = agent.run({})
            self.assertEqual(rep_sim.metrics["real_net_usd"], 0.0)
            self.assertGreater(rep_sim.metrics["simulated_net_usd"], 20.0)

            plan = json.loads((tmp_root / "data" / "reinvestment_plan.json").read_text(encoding="utf-8"))
            self.assertEqual(plan["real_ladder"]["current_level"], 0)
            self.assertEqual(plan["preview_ladder_with_simulation"]["current_level"], 1)

            agent.reset_simulation()
            rep_clean = agent.run({})
            self.assertEqual(rep_clean.metrics["simulated_net_usd"], 0.0)

            agent.record_sale("sistema-costeo-recetas-pro", "crypto", 30.0, simulated=False)
            rep_l1 = agent.run({})
            self.assertEqual(rep_l1.metrics["real_level"], 1)

            agent.record_sale("kit-rentabilidad-reposteria", "crypto", 60.0, simulated=False)
            rep_l2 = agent.run({})
            self.assertEqual(rep_l2.metrics["real_level"], 2)

            agent.record_sale("control-financiero-restaurante", "crypto", 220.0, simulated=False)
            rep_l3 = agent.run({})
            self.assertEqual(rep_l3.metrics["real_level"], 3)


if __name__ == "__main__":
    unittest.main()
