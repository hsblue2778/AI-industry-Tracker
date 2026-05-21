"""Shared HTTP defaults for all live fetchers."""

from __future__ import annotations

from datetime import datetime, timezone
import os
import requests

USER_AGENT = os.environ.get(
    "TRACKER_USER_AGENT",
    "AI-Cycle-Tracker/0.1 (research; contact: hsblue2778@gmail.com)",
)

DEFAULT_HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "application/json, text/html;q=0.9, */*;q=0.5",
    "Accept-Language": "en-US,en;q=0.9,ko;q=0.8",
}

TIMEOUT = 8.0


def get(url: str, headers: dict | None = None, **kwargs) -> requests.Response:
    h = dict(DEFAULT_HEADERS)
    if headers:
        h.update(headers)
    return requests.get(url, headers=h, timeout=TIMEOUT, **kwargs)


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def failed(source: str, error: str) -> dict:
    return {
        "live": False,
        "fetched_at": now_iso(),
        "source": source,
        "value": None,
        "error": error,
    }


def succeeded(source: str, value, **extra) -> dict:
    out = {
        "live": True,
        "fetched_at": now_iso(),
        "source": source,
        "value": value,
    }
    out.update(extra)
    return out
