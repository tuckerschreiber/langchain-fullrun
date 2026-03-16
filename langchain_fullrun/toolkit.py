"""Fullrun toolkit — returns all Fullrun tools for use with LangChain agents."""

from __future__ import annotations

from typing import List

from langchain_core.tools import BaseTool

from langchain_fullrun.client import FullrunClient
from langchain_fullrun.tools import (
    FullrunTriageTool,
    FullrunListCampaignsTool,
    FullrunGetPerformanceTool,
    FullrunListKeywordsTool,
    FullrunRunOptimizationTool,
)


class FullrunToolkit:
    """Toolkit that provides all Fullrun Google Ads management tools.

    Usage:
        toolkit = FullrunToolkit(api_key="frun_...")
        tools = toolkit.get_tools()
    """

    def __init__(
        self,
        api_key: str | None = None,
        api_url: str = "https://www.fullrun.app",
    ) -> None:
        self.client = FullrunClient(api_key=api_key, api_url=api_url)

    def get_tools(self) -> List[BaseTool]:
        """Return all Fullrun tools."""
        return [
            FullrunTriageTool(client=self.client),
            FullrunListCampaignsTool(client=self.client),
            FullrunGetPerformanceTool(client=self.client),
            FullrunListKeywordsTool(client=self.client),
            FullrunRunOptimizationTool(client=self.client),
        ]
