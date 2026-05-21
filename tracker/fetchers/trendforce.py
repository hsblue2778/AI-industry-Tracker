"""TrendForce press-center headline scraper for DRAM / NAND / HBM news."""

from __future__ import annotations

from bs4 import BeautifulSoup

from ._common import get, failed, succeeded

LISTING = "https://www.trendforce.com/presscenter"


def fetch() -> dict:
    try:
        r = get(LISTING)
    except Exception as exc:
        return failed(LISTING, f"request failed: {exc}")
    if r.status_code != 200:
        return failed(LISTING, f"HTTP {r.status_code}")

    soup = BeautifulSoup(r.text, "lxml")
    headlines: list[dict] = []
    for a in soup.find_all("a"):
        text = (a.get_text() or "").strip()
        if not text or len(text) < 25:
            continue
        if any(k in text.lower() for k in ("dram", "nand", "hbm", "memory", "ai")):
            href = a.get("href", "")
            headlines.append({"title": text, "url": href})
        if len(headlines) >= 12:
            break

    if not headlines:
        return failed(LISTING, "no memory headlines matched")

    return succeeded(LISTING, headlines[0]["title"], headlines=headlines[:8])
