"""Zero-dependency local HTTP server for SoloMargin public preview (/) and admin dashboard (/dashboard/)."""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import socketserver
from pathlib import Path
from typing import Any

from agents import TreasuryAgent
from agents.base import read_json
from orchestrator import run_pipeline

ROOT_DIR = Path(__file__).resolve().parent


class SoloMarginHandler(http.server.SimpleHTTPRequestHandler):
    """Serves dist/ at /, dashboard/ at /dashboard/, and JSON control endpoints under /api/*."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, directory=str(ROOT_DIR / "dist"), **kwargs)

    def translate_path(self, path: str) -> str:
        clean = path.split("?", 1)[0].split("#", 1)[0]
        if clean == "/dashboard" or clean.startswith("/dashboard/"):
            rel = clean[len("/dashboard"):].lstrip("/")
            target = ROOT_DIR / "dashboard" / (rel or "index.html")
            return str(target)
        return super().translate_path(path)

    def _send_json(self, code: int, payload: dict[str, Any]) -> None:
        raw = json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        if self.path.split("?", 1)[0] == "/api/status":
            data_dir = ROOT_DIR / "data"
            payload = {
                "latest_run": read_json(data_dir / "runs" / "latest_run.json", {}),
                "qa_report": read_json(data_dir / "qa_report.json", {}),
                "products_catalog": read_json(data_dir / "products_catalog.json", {}),
                "reinvestment_plan": read_json(data_dir / "reinvestment_plan.json", {}),
                "opportunities": read_json(data_dir / "opportunities.json", {}),
                "distribution_state": read_json(data_dir / "distribution_state.json", {}),
            }
            self._send_json(200, payload)
            return
        super().do_GET()

    def do_POST(self) -> None:  # noqa: N802
        route = self.path.split("?", 1)[0]
        length = int(self.headers.get("Content-Length", "0") or "0")
        body = self.rfile.read(length) if length > 0 else b"{}"
        try:
            payload = json.loads(body.decode("utf-8")) if body else {}
        except json.JSONDecodeError:
            payload = {}

        if route == "/api/run":
            summary = run_pipeline("full", ROOT_DIR)
            self._send_json(200, summary)
            return
        if route == "/api/autopilot":
            summary = run_pipeline("autopilot", ROOT_DIR)
            self._send_json(200, summary)
            return
        if route == "/api/simulate-sale":
            agent = TreasuryAgent(ROOT_DIR)
            entry = agent.record_sale(
                product_slug=str(payload.get("product_slug", "sistema-costeo-recetas-pro")),
                channel=str(payload.get("channel", "paypal")),
                gross_usd=float(payload.get("amount", 15.0)),
                simulated=True,
            )
            run_pipeline("treasury", ROOT_DIR)
            self._send_json(200, {"recorded": entry})
            return
        if route == "/api/reset-simulation":
            agent = TreasuryAgent(ROOT_DIR)
            agent.reset_simulation()
            run_pipeline("treasury", ROOT_DIR)
            self._send_json(200, {"status": "cleared"})
            return

        self._send_json(404, {"error": "Unknown endpoint"})

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return


class ReusableTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True


def main() -> None:
    parser = argparse.ArgumentParser(description="SoloMargin Local Dashboard & Preview Server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8787)
    args = parser.parse_args()

    handler = functools.partial(SoloMarginHandler)
    with ReusableTCPServer((args.host, args.port), handler) as httpd:
        print(f"SoloMargin server running:")
        print(f"  - Public site preview : http://{args.host}:{args.port}/")
        print(f"  - Agent Dashboard     : http://{args.host}:{args.port}/dashboard/")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
