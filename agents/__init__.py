"""SoloMargin multi-agent system package."""

from .base import AgentReport, BaseAgent
from .builder import BuilderAgent
from .copywriter_seo import CopywriterSEOAgent
from .qa_publisher import QAPublisherAgent
from .researcher import ResearcherAgent
from .treasury import TreasuryAgent

__all__ = [
    "AgentReport",
    "BaseAgent",
    "ResearcherAgent",
    "BuilderAgent",
    "CopywriterSEOAgent",
    "QAPublisherAgent",
    "TreasuryAgent",
]
