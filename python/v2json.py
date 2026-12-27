"""Small client for the V2JSON API with Retry-After handling on 429."""
from __future__ import annotations

import time
from typing import Any

import requests

BASE_URL = "https://v2json.skyv2x.com/api/v1"
DEFAULT_RETRY_AFTER = 10


STATION_ID_KEYS = ("stationID", "stationId")


def station_id_key(header: dict[str, Any]) -> str:
    return next(k for k in STATION_ID_KEYS if k in header)


class V2JsonError(Exception):
    def __init__(self, status: int, detail: str):
        super().__init__(f"{status}: {detail}")
        self.status = status
        self.detail = detail


class Client:
    def __init__(self, base_url: str = BASE_URL, max_retries: int = 3, session: requests.Session | None = None):
        self.base_url = base_url.rstrip("/")
        self.max_retries = max_retries
        self.session = session or requests.Session()

    def _request(self, method: str, path: str, body: dict | None = None) -> dict[str, Any]:
        for attempt in range(self.max_retries + 1):
            res = self.session.request(method, f"{self.base_url}{path}", json=body, timeout=30)
            if res.status_code == 429 and attempt < self.max_retries:
                time.sleep(int(res.headers.get("Retry-After", DEFAULT_RETRY_AFTER)))
                continue
            if not res.ok:
                try:
                    detail = res.json().get("detail") or res.json().get("message") or res.text
                except ValueError:
                    detail = res.text
                raise V2JsonError(res.status_code, str(detail))
            return res.json()
        raise AssertionError("unreachable")

    def types(self) -> list[dict[str, Any]]:
        return self._request("GET", "/types")["types"]

    def sample(self, type_id: str) -> dict[str, Any]:
        return self._request("GET", f"/samples/{type_id}")

    def decode(self, hex_string: str, type: str = "auto", enrich: bool = True) -> dict[str, Any]:
        return self._request("POST", "/decode", {"hex": hex_string, "type": type, "enrich": enrich})

    def encode(self, payload: dict[str, Any], type: str) -> dict[str, Any]:
        return self._request("POST", "/encode", {"payload": payload, "type": type})

    def verify(self, hex_string: str) -> dict[str, Any]:
        return self._request("POST", "/verify", {"hex": hex_string})
