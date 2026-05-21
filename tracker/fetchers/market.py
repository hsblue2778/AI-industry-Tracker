"""yfinance fetchers for stock / index data.

Tickers:
  ^SOX     PHLX Semiconductor Index
  SOXX     iShares Semiconductor ETF
  SMH      VanEck Semiconductor ETF
  NVDA     Nvidia
  TSM      TSMC ADR
  ASML     ASML
  005930.KS Samsung Electronics
  000660.KS SK Hynix
  AVGO     Broadcom
  AMD      AMD
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from ._common import now_iso, failed, succeeded

TICKERS = {
    "^SOX":      "PHLX Semiconductor Index",
    "SOXX":      "iShares Semiconductor ETF",
    "SMH":       "VanEck Semiconductor ETF",
    "NVDA":      "Nvidia",
    "TSM":       "TSMC ADR",
    "ASML":      "ASML",
    "AVGO":      "Broadcom",
    "AMD":       "AMD",
    "MSFT":      "Microsoft",
    "GOOGL":     "Alphabet (A)",
    "AMZN":      "Amazon",
    "META":      "Meta",
    "ORCL":      "Oracle",
    "MU":        "Micron",
    "005930.KS": "Samsung Electronics (005930.KS)",
    "000660.KS": "SK Hynix (000660.KS)",
}

SOURCE = "https://finance.yahoo.com (via yfinance)"


def _fetch_one(ticker: str) -> Optional[dict]:
    try:
        import yfinance as yf
    except Exception as exc:  # pragma: no cover
        return {"error": f"yfinance unavailable: {exc}"}

    try:
        tk = yf.Ticker(ticker)
        hist = tk.history(period="1mo", auto_adjust=False)
        if hist is None or hist.empty:
            return {"error": "no history"}
        last = hist.iloc[-1]
        prev = hist.iloc[-2] if len(hist) >= 2 else last
        close = float(last["Close"])
        prev_close = float(prev["Close"])
        pct = (close / prev_close - 1.0) * 100.0 if prev_close else 0.0
        hi52 = float(hist["High"].max())
        lo52 = float(hist["Low"].min())
        # try info for proper 52-wk
        try:
            info = tk.fast_info  # type: ignore[attr-defined]
            hi52 = float(getattr(info, "year_high", hi52) or hi52)
            lo52 = float(getattr(info, "year_low", lo52) or lo52)
        except Exception:
            pass
        last_date = hist.index[-1]
        return {
            "ticker": ticker,
            "close": close,
            "pct_change": pct,
            "high_52w": hi52,
            "low_52w": lo52,
            "as_of": last_date.isoformat() if hasattr(last_date, "isoformat") else str(last_date),
        }
    except Exception as exc:
        return {"error": str(exc)}


def fetch() -> dict:
    """Return a dict keyed by ticker with last close + day pct + 52-wk range."""
    results: dict[str, dict] = {}
    any_ok = False
    for ticker, label in TICKERS.items():
        r = _fetch_one(ticker)
        if r and "error" not in r:
            any_ok = True
            results[ticker] = r | {"label": label}
        else:
            results[ticker] = {"label": label, "error": (r or {}).get("error", "unknown")}

    if any_ok:
        return succeeded(SOURCE, results)
    return failed(SOURCE, "all tickers failed")
