"""FRED API fetcher (optional — requires FRED_API_KEY env var).

Series:
  BAMLC0A4CBBB  ICE BofA US Corporate BBB Option-Adjusted Spread  (bp / 100)
  FEDFUNDS      Effective Federal Funds Rate
  T10Y2Y        10Y-2Y Treasury constant-maturity spread
  NASDAQSOX     PHLX Semiconductor Index
"""

from __future__ import annotations

import os
from typing import Optional

from ._common import get, failed, succeeded

API = "https://api.stlouisfed.org/fred/series/observations"

SERIES = {
    "BAMLC0A4CBBB": "ICE BofA US Corporate BBB OAS",
    "FEDFUNDS":     "Effective Federal Funds Rate",
    "T10Y2Y":       "10Y-2Y Treasury spread",
    "NASDAQSOX":    "PHLX Semiconductor Index",
}


def _fetch_series(series_id: str, api_key: str) -> Optional[dict]:
    params = {
        "series_id": series_id,
        "api_key": api_key,
        "file_type": "json",
        "sort_order": "desc",
        "limit": 30,
    }
    r = get(API, params=params)
    if r.status_code != 200:
        return {"error": f"HTTP {r.status_code}"}
    data = r.json()
    obs = [o for o in data.get("observations", []) if o.get("value") not in (".", None)]
    if not obs:
        return {"error": "no observations"}
    latest = obs[0]
    try:
        latest_val = float(latest["value"])
    except (TypeError, ValueError):
        return {"error": f"bad value {latest!r}"}
    # 4-week prior
    prior = obs[min(20, len(obs) - 1)]
    try:
        prior_val = float(prior["value"])
    except (TypeError, ValueError):
        prior_val = latest_val
    return {
        "latest": latest_val,
        "latest_date": latest["date"],
        "change_4w": latest_val - prior_val,
        "prior_date": prior["date"],
    }


def fetch() -> dict:
    api_key = os.environ.get("FRED_API_KEY")
    source = "https://fred.stlouisfed.org"
    if not api_key:
        return failed(source, "FRED_API_KEY env var not set; skipping FRED.")

    results: dict[str, dict] = {}
    any_ok = False
    for sid, label in SERIES.items():
        r = _fetch_series(sid, api_key)
        if r and "error" not in r:
            any_ok = True
            results[sid] = r | {"label": label}
        else:
            results[sid] = {"label": label, "error": (r or {}).get("error", "unknown")}
    if any_ok:
        return succeeded(source, results)
    return failed(source, "all FRED series failed")
