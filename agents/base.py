"""Shared base primitives for all SoloMargin agents."""

from __future__ import annotations

import json
import time
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .llm_client import LLMClient


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def read_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


@dataclass
class AgentReport:
    agent_name: str
    role: str
    status: str  # "ok" | "warning" | "error"
    summary: str
    started_at: str
    finished_at: str
    duration_seconds: float
    artifacts: list[str] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class BaseAgent(ABC):
    """Abstract base class for pipeline agents."""

    name: str = "base"
    role: str = "Base Agent"

    def __init__(self, root_dir: Path, llm: LLMClient | None = None) -> None:
        self.root_dir = root_dir
        self.config_dir = root_dir / "config"
        self.data_dir = root_dir / "data"
        self.dist_dir = root_dir / "dist"
        self.products_dir = root_dir / "products"
        self.distribution_dir = root_dir / "distribution"
        self.llm = llm or LLMClient()

    def load_settings(self) -> dict[str, Any]:
        return read_json(self.config_dir / "settings.json", {})

    def load_monetization(self) -> dict[str, Any]:
        return read_json(self.config_dir / "monetization.json", {})

    def run(self, context: dict[str, Any] | None = None) -> AgentReport:
        ctx = context if context is not None else {}
        started_at = utc_now_iso()
        t0 = time.perf_counter()
        artifacts: list[str] = []
        metrics: dict[str, Any] = {}
        errors: list[str] = []
        status = "ok"
        summary = ""

        try:
            result = self.execute(ctx)
            status = result.get("status", "ok")
            summary = result.get("summary", "Completed")
            artifacts = result.get("artifacts", [])
            metrics = result.get("metrics", {})
            errors = result.get("errors", [])
        except Exception as exc:  # pragma: no cover - defensive boundary
            status = "error"
            summary = f"Failed: {exc}"
            errors = [str(exc)]

        duration = round(time.perf_counter() - t0, 3)
        report = AgentReport(
            agent_name=self.name,
            role=self.role,
            status=status,
            summary=summary,
            started_at=started_at,
            finished_at=utc_now_iso(),
            duration_seconds=duration,
            artifacts=artifacts,
            metrics=metrics,
            errors=errors,
        )
        self._save_agent_log(report)
        return report

    def _save_agent_log(self, report: AgentReport) -> None:
        log_path = self.data_dir / "runs" / f"agent_{self.name}.json"
        write_json(log_path, report.to_dict())

    @abstractmethod
    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        """Run agent-specific logic and return summary, artifacts, metrics, status."""
