"""SIA monthly global semiconductor sales press release scraper.

semiconductors.org publishes a release ~5th of each month titled
'Global Semiconductor Sales Increased X.X% Year-to-Year in <Month>'.
"""

from __future__ import annotations

from bs4 import BeautifulSoup

from ._common import get, failed, succeeded

LISTING = "https://www.semiconductors.org/news-events/latest-news/"


def fetch() -> dict:
    try:
        r = get(LISTING)
    except Exception as exc:
        return failed(LISTING, f"request failed: {exc}")
    if r.status_code != 200:
        return failed(LISTING, f"HTTP {r.status_code}")

    soup = BeautifulSoup(r.text, "lxml")
    items = []
    for a in soup.find_all("a"):
        text = (a.get_text() or "").strip()
        if "Global Semiconductor Sales" in text:
            href = a.get("href", "")
            items.append({"title": text, "url": href})

    if not items:
        return failed(LISTING, "no SIA monthly release matched")

    latest = items[0]
    return succeeded(LISTING, latest["title"], url=latest["url"], all=items[:3])
