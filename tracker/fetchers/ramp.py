"""Ramp AI Index scraper (ramp.com/leading-indicators)."""

from __future__ import annotations

import re

from bs4 import BeautifulSoup

from ._common import get, failed, succeeded

URL = "https://ramp.com/leading-indicators"


def fetch() -> dict:
    try:
        r = get(URL)
    except Exception as exc:
        return failed(URL, f"request failed: {exc}")
    if r.status_code != 200:
        return failed(URL, f"HTTP {r.status_code}")

    soup = BeautifulSoup(r.text, "lxml")
    text = soup.get_text(" ", strip=True)

    pcts = re.findall(r"(?:Anthropic|OpenAI)[^.]{0,80}?(\d{1,2}\.\d)\s*%", text)
    headline = ""
    m = re.search(r"(AI[^.]{0,200}?\d{1,2}\.\d\s*%[^.]{0,200}\.)", text)
    if m:
        headline = m.group(1)

    if not headline and not pcts:
        return failed(URL, "no AI Index percentages found in page text")

    return succeeded(URL, headline or "AI Index page parsed", percentages=pcts)
