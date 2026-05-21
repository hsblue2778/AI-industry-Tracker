"""SEC EDGAR XBRL fetcher — hyperscaler PP&E payments (cash capex proxy).

Endpoint:
  https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{tag}.json

Tag PaymentsToAcquirePropertyPlantAndEquipment captures cash capex.
Rate limit: 10 req/sec hard cap; SEC blocks ~10 min on 429.
"""

from __future__ import annotations

from datetime import datetime
import time

from ._common import get, failed, succeeded

CIKS = {
    "MSFT":  "0000789019",
    "GOOGL": "0001652044",
    "AMZN":  "0001018724",
    "META":  "0001326801",
    "ORCL":  "0001341439",
    "NVDA":  "0001045810",
    "AMAT":  "0000006951",
    "LRCX":  "0000707549",
    "KLAC":  "0000319201",
    "MU":    "0000723125",
}

TAG = "PaymentsToAcquirePropertyPlantAndEquipment"
SOURCE = "https://data.sec.gov/api/xbrl"


def _fetch_one(cik: str) -> dict:
    url = f"{SOURCE}/companyconcept/CIK{cik}/us-gaap/{TAG}.json"
    r = get(url)
    if r.status_code != 200:
        return {"error": f"HTTP {r.status_code}"}
    try:
        data = r.json()
    except Exception as exc:
        return {"error": f"JSON parse: {exc}"}

    units = data.get("units", {}).get("USD", [])
    if not units:
        return {"error": "no USD units"}

    # Most recent 8 quarterly form-10-Q/10-K filings, ordered by end date
    quarters = [u for u in units if u.get("fp") in ("Q1", "Q2", "Q3", "FY")]
    quarters.sort(key=lambda x: x.get("end", ""), reverse=True)

    if not quarters:
        return {"error": "no quarterly data"}

    latest = quarters[0]
    latest_val = float(latest.get("val", 0))
    latest_end = latest.get("end", "")
    latest_fp = latest.get("fp", "")
    latest_fy = latest.get("fy", "")

    # Find same-fp value from prior fiscal year for YoY
    yoy_pct = None
    for q in quarters[1:]:
        if q.get("fp") == latest_fp and q.get("fy") == latest_fy - 1:
            prior_val = float(q.get("val", 0))
            if prior_val:
                yoy_pct = (latest_val / prior_val - 1.0) * 100.0
            break

    return {
        "latest_usd": latest_val,
        "latest_end": latest_end,
        "latest_fp": latest_fp,
        "latest_fy": latest_fy,
        "yoy_pct": yoy_pct,
    }


def fetch() -> dict:
    results: dict[str, dict] = {}
    any_ok = False
    for ticker, cik in CIKS.items():
        r = _fetch_one(cik)
        if "error" not in r:
            any_ok = True
        results[ticker] = r
        time.sleep(0.12)  # ~8 req/s, safely below 10 req/s cap

    if any_ok:
        return succeeded(SOURCE, results)
    return failed(SOURCE, "all EDGAR queries failed (rate limit or User-Agent issue)")
