from __future__ import annotations

from typing import Any, Dict, Optional

import allure
import requests

from config.settings import settings


class ApiClient:
    """Thin wrapper around requests to interact with Skyeng teacher API."""

    def __init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
        if settings.api_auth_cookie:
            self.session.headers["Cookie"] = settings.api_auth_cookie

    def _build_url(self, path: str) -> str:
        return f"{settings.api_base_url.rstrip('/')}/{path.lstrip('/')}"

    def _request(
        self, method: str, path: str, *, json_payload: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        url = self._build_url(path)
        with allure.step(f"Send {method} request to {url}"):
            response = self.session.request(
                method=method, url=url, json=json_payload, timeout=settings.api_timeout
            )
        return response

    def create_personal_event(self, payload: Dict[str, Any]) -> requests.Response:
        """Create a personal event entry."""
        return self._request("POST", "schedule/createPersonal", json_payload=payload)

    def update_personal_event(self, payload: Dict[str, Any]) -> requests.Response:
        """Update a previously created personal event."""
        return self._request("POST", "schedule/updatePersonal", json_payload=payload)

    def remove_personal_event(self, payload: Dict[str, Any]) -> requests.Response:
        """Delete a personal event."""
        return self._request("POST", "schedule/removePersonal", json_payload=payload)

    def list_events(self, payload: Dict[str, Any]) -> requests.Response:
        """Retrieve events within a given time window."""
        return self._request("POST", "schedule/events", json_payload=payload)

