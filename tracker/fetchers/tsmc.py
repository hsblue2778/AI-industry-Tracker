"""TSMC monthly revenue scraper (pr.tsmc.com).

Posts on the 10th of each month. Parse the title — typical format:
  "TSMC Reports April 2026 Revenue"
"""

from __future__ import annotations

import re
from typing import Optional

from bs4 import BeautifulSoup

from ._common import get, failed, succeeded

LISTING = "https://pr.tsmc.com/english/news"


def fetch() -> dict:
    try:
        r = get(LISTING)
    except Exception as exc:
        return failed(LISTING, f"request failed: {exc}")
    if r.status_code != 200:
        return failed(LISTING, f"HTTP {r.status_code}")

    soup = BeautifulSoup(r.text, "lxml")
    # find anchor tags with revenue-release titles
    candidates = []
    for a in soup.find_all("a"):
        text = (a.get_text() or "").strip()
        if not text:
            continue
        if re.search(r"Reports\s+\w+\s+20\d\d\s+Revenue", text, re.I):
            href = a.get("href", "")
            if href and not href.startswith("http"):
                href = "https://pr.tsmc.com" + href
            candidates.append({"title": text, "url": href})

    if not candidates:
        return failed(LISTING, "no revenue release links matched")

    latest = candidates[0]
    return succeeded(LISTING, latest["title"], url=latest["url"], all=candidates[:3])
