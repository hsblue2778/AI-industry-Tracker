"""Google News RSS aggregator for the policy / funding headlines.

Uses stdlib XML parsing (no feedparser) so we don't depend on the legacy
`sgmllib3k` package that no longer builds on modern Python.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from urllib.parse import quote_plus

from ._common import get, failed, succeeded

QUERIES = {
    "bond_issuance":  '(Oracle OR Meta OR Alphabet OR Amazon OR Microsoft) (bond OR notes) ("AI" OR data center)',
    "ppa":            "(Microsoft OR Amazon OR Google OR Meta) (PPA OR nuclear OR data center power)",
    "export_control": "(BIS OR Commerce Department) (H200 OR Blackwell OR export control OR Nvidia)",
    "chips_act":      '"CHIPS Act" OR "Advanced Manufacturing Investment Credit"',
    "anthropic_arr":  "(Anthropic OR Claude) (ARR OR revenue OR funding)",
    "openai_arr":     "(OpenAI OR ChatGPT) (ARR OR revenue OR raise)",
    "hbm":            '"HBM" OR "high bandwidth memory" (SK Hynix OR Samsung OR Micron)',
    "tsmc":           "TSMC monthly revenue OR Q1 OR Q2 2026",
}

BASE = "https://news.google.com/rss/search?q={q}&hl=en-US&gl=US&ceid=US:en"


def _parse_rss(xml_text: str, max_items: int = 4) -> list[dict]:
    items: list[dict] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return items
    channel = root.find("channel")
    if channel is None:
        return items
    for it in channel.findall("item")[:max_items]:
        items.append({
            "title":     (it.findtext("title") or "").strip(),
            "link":      (it.findtext("link") or "").strip(),
            "published": (it.findtext("pubDate") or "").strip(),
            "source":    (it.findtext("source") or "").strip(),
        })
    return items


def _fetch_topic(query: str, max_items: int = 4) -> list[dict]:
    url = BASE.format(q=quote_plus(query))
    try:
        r = get(url)
    except Exception:
        return []
    if r.status_code != 200:
        return []
    return _parse_rss(r.text, max_items=max_items)


def fetch() -> dict:
    results: dict[str, list[dict]] = {}
    any_ok = False
    for key, q in QUERIES.items():
        items = _fetch_topic(q)
        if items:
            any_ok = True
        results[key] = items

    src = "Google News RSS"
    if any_ok:
        return succeeded(src, results)
    return failed(src, "no news topics returned items")
