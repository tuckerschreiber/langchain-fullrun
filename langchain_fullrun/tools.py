"""LangChain tools for Fullrun Google Ads management."""

from __future__ import annotations

import json
from typing import Optional, Type

from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field

from langchain_fullrun.client import FullrunClient


class FullrunTriageTool(BaseTool):
    """Diagnose Google Ads account health. Returns prioritized issues
    (CRITICAL > HIGH > MEDIUM > LOW). Always call this first before
    taking any action on the account."""

    name: str = "fullrun_triage"
    description: str = (
        "Diagnose Google Ads account health. Returns prioritized issues "
        "(CRITICAL > HIGH > MEDIUM > LOW). Always call this first before "
        "taking any action."
    )
    client: FullrunClient

    class Config:
        arbitrary_types_allowed = True

    def _run(self) -> str:
        result = self.client.get("/triage")
        return json.dumps(result, indent=2)


class FullrunListCampaignsTool(BaseTool):
    """List all Google Ads campaigns with their status, budget, ad groups,
    keywords, and performance metrics."""

    name: str = "fullrun_list_campaigns"
    description: str = (
        "List all Google Ads campaigns with status, budget, and performance metrics."
    )
    client: FullrunClient

    class Config:
        arbitrary_types_allowed = True

    def _run(self) -> str:
        result = self.client.get("/campaigns")
        return json.dumps(result, indent=2)


class _PerformanceInput(BaseModel):
    days: int = Field(default=7, description="Number of days to look back (1-90)")


class FullrunGetPerformanceTool(BaseTool):
    """Get account performance metrics (clicks, impressions, conversions,
    CPA, ROAS) for a specified date range."""

    name: str = "fullrun_get_performance"
    description: str = (
        "Get Google Ads account performance metrics (clicks, impressions, "
        "conversions, CPA) for 1-90 days."
    )
    args_schema: Type[BaseModel] = _PerformanceInput
    client: FullrunClient

    class Config:
        arbitrary_types_allowed = True

    def _run(self, days: int = 7) -> str:
        result = self.client.get("/performance", params={"days": str(days)})
        return json.dumps(result, indent=2)


class _KeywordsInput(BaseModel):
    campaign_id: Optional[str] = Field(
        default=None, description="Filter keywords by campaign ID"
    )


class FullrunListKeywordsTool(BaseTool):
    """List keywords with performance data, optionally filtered by campaign."""

    name: str = "fullrun_list_keywords"
    description: str = (
        "List Google Ads keywords with performance data. "
        "Optionally filter by campaign ID."
    )
    args_schema: Type[BaseModel] = _KeywordsInput
    client: FullrunClient

    class Config:
        arbitrary_types_allowed = True

    def _run(self, campaign_id: Optional[str] = None) -> str:
        params = {}
        if campaign_id:
            params["campaignId"] = campaign_id
        result = self.client.get("/keywords", params=params or None)
        return json.dumps(result, indent=2)


class FullrunRunOptimizationTool(BaseTool):
    """Trigger a full AI-powered optimization run on the Google Ads account.
    The agent will triage the account and fix the highest-priority issues.
    Rate limited to 1 run per hour."""

    name: str = "fullrun_run_optimization"
    description: str = (
        "Trigger AI-powered optimization of Google Ads account. "
        "Fixes highest-priority issues automatically. Rate limited to 1/hour."
    )
    client: FullrunClient

    class Config:
        arbitrary_types_allowed = True

    def _run(self) -> str:
        result = self.client.post("/run-agent")
        return json.dumps(result, indent=2)
