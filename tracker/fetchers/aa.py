"""Artificial Analysis frontier-intelligence scraper.

The site exposes a JSON-LD table of model intelligence scores and $/token.
Aggressive scraping is throttled — fetch at most 1x per refresh.
"""

from __future__ import annotations

import re

from bs4 import BeautifulSoup

from ._common import get, failed, succeeded

URL = "https://artificialanalysis.ai/models"


def fetch() -> dict:
    try:
        r = get(URL)
    except Exception as exc:
        return failed(URL, f"request failed: {exc}")
    if r.status_code != 200:
        return failed(URL, f"HTTP {r.status_code}")

    soup = BeautifulSoup(r.text, "lxml")
    text = soup.get_text(" ", strip=True)

    # capture phrases like "Intelligence Index 60" or "GPT-5.5 ... 60"
    model_mentions = []
    for kw in ("GPT-5.5", "Claude Opus", "Gemini 3", "Llama 4", "Qwen", "DeepSeek"):
        if kw.lower() in text.lower():
            # grab ±60 chars of context
            i = text.lower().find(kw.lower())
            model_mentions.append(text[max(0, i - 10) : i + 120])

    if not model_mentions:
        return failed(URL, "no frontier model mentions found")

    headline = "Frontier model index parsed from page"
    return succeeded(URL, headline, mentions=model_mentions[:6])
