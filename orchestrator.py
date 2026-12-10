"""Master CLI orchestrator for the SoloMargin 7-agent autonomous system."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from agents import (
    BuilderAgent,
    CopywriterSEOAgent,
    DistributorAgent,
    GitSyncAgent,
    QAPublisherAgent,
    ResearcherAgent,
    TreasuryAgent,
)
from agents.base import utc_now_iso, write_json
from agents.llm_client import LLMClient, load_env_file

ROOT_DIR = Path(__file__).resolve().parent


def run_pipeline(mode: str, root_dir: Path = ROOT_DIR) -> dict[str, Any]:
    load_env_file(root_dir)
    llm = LLMClient()
    context: dict[str, Any] = {}

    if mode == "full":
        context["live_distribute"] = False
        context["auto_push"] = False
        pipeline = [
            ResearcherAgent(root_dir, llm=llm),
            BuilderAgent(root_dir, llm=llm),
            CopywriterSEOAgent(root_dir, llm=llm),
            QAPublisherAgent(root_dir, llm=llm),
            TreasuryAgent(root_dir, llm=llm),
            DistributorAgent(root_dir, llm=llm),
            GitSyncAgent(root_dir, llm=llm),
        ]
    elif mode == "build":
        pipeline = [
            BuilderAgent(root_dir, llm=llm),
            CopywriterSEOAgent(root_dir, llm=llm),
            QAPublisherAgent(root_dir, llm=llm),
        ]
    elif mode == "treasury":
        pipeline = [
            TreasuryAgent(root_dir, llm=llm),
        ]
    elif mode == "distribute":
        context["live_distribute"] = True
        pipeline = [
            DistributorAgent(root_dir, llm=llm),
        ]
    elif mode == "deploy":
        context["auto_push"] = True
        pipeline = [
            BuilderAgent(root_dir, llm=llm),
            CopywriterSEOAgent(root_dir, llm=llm),
            QAPublisherAgent(root_dir, llm=llm),
            GitSyncAgent(root_dir, llm=llm),
        ]
    elif mode == "autopilot":
        context["auto_push"] = True
        context["live_distribute"] = True
        pipeline = [
            ResearcherAgent(root_dir, llm=llm),
            BuilderAgent(root_dir, llm=llm),
            CopywriterSEOAgent(root_dir, llm=llm),
            QAPublisherAgent(root_dir, llm=llm),
            TreasuryAgent(root_dir, llm=llm),
            GitSyncAgent(root_dir, llm=llm),
            DistributorAgent(root_dir, llm=llm),
        ]
    else:
        raise ValueError(f"Unsupported mode: {mode}")

    reports = []
    overall_status = "ok"
    for agent in pipeline:
        rep = agent.run(context)
        reports.append(rep.to_dict())
        print(f"[{rep.status.upper()}] {rep.agent_name} ({rep.duration_seconds}s) -> {rep.summary}")
        if rep.status == "error":
            overall_status = "error"
            for err in rep.errors:
                print(f"   ERROR: {err}")

    run_summary = {
        "run_at": utc_now_iso(),
        "mode": mode,
        "overall_status": overall_status,
        "agents": reports,
    }
    write_json(root_dir / "data" / "runs" / "latest_run.json", run_summary)
    return run_summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SoloMargin 7-Agent Orchestrator")
    parser.add_argument(
        "--mode",
        choices=["full", "build", "treasury", "distribute", "deploy", "autopilot"],
        default="full",
        help="Pipeline mode to execute.",
    )
    parser.add_argument("--record-sale", action="store_true", help="Record a real or simulated sale.")
    parser.add_argument("--product", default="freelance-pricing-os", help="Product slug for recorded sale.")
    parser.add_argument("--channel", choices=["paypal", "crypto"], default="paypal", help="Payment channel.")
    parser.add_argument("--amount", type=float, default=19.0, help="Gross sale amount in USD.")
    parser.add_argument("--simulated", action="store_true", help="Mark recorded sale as simulation/test data.")
    parser.add_argument("--reset-simulation", action="store_true", help="Clear simulated test sales.")

    args = parser.parse_args(argv)
    load_env_file(ROOT_DIR)

    if args.reset_simulation:
        t_agent = TreasuryAgent(ROOT_DIR)
        t_agent.reset_simulation()
        run_pipeline("treasury", ROOT_DIR)
        print("Simulated sales cleared.")
        return 0

    if args.record_sale:
        t_agent = TreasuryAgent(ROOT_DIR)
        entry = t_agent.record_sale(
            product_slug=args.product,
            channel=args.channel,
            gross_usd=args.amount,
            simulated=args.simulated,
        )
        print(f"Sale recorded ({'SIM' if args.simulated else 'REAL'}): {entry}")
        run_pipeline("treasury", ROOT_DIR)
        return 0

    summary = run_pipeline(args.mode, ROOT_DIR)
    return 0 if summary["overall_status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
