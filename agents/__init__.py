"""SoloMargin multi-agent system package."""

from .base import AgentReport, BaseAgent
from .builder import BuilderAgent
from .copywriter_seo import CopywriterSEOAgent
from .distributor import DistributorAgent
from .git_deployer import GitSyncAgent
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
    "DistributorAgent",
    "GitSyncAgent",
]
