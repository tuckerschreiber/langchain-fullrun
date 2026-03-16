"""HTTP client for the Fullrun API."""

from __future__ import annotations

import os
from typing import Any

import httpx


class FullrunClient:
    """Thin HTTP client for the Fullrun v1 API."""

    def __init__(
        self,
        api_key: str | None = None,
        api_url: str = "https://www.fullrun.app",
    ) -> None:
        self.api_key = api_key or os.environ.get("FULLRUN_API_KEY", "")
        if not self.api_key:
            raise ValueError(
                "Fullrun API key is required. Pass api_key= or set FULLRUN_API_KEY."
            )
        self.api_url = api_url.rstrip("/")
        self._client = httpx.Client(
            base_url=f"{self.api_url}/api/v1",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            timeout=300,
        )

    def get(self, endpoint: str, params: dict[str, str] | None = None) -> Any:
        resp = self._client.get(endpoint, params=params)
        resp.raise_for_status()
        return resp.json()

    def post(self, endpoint: str) -> Any:
        resp = self._client.post(endpoint)
        resp.raise_for_status()
        return resp.json()
