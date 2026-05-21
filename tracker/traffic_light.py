"""Traffic-light threshold evaluation for each tracked indicator.

Encodes the GREEN / YELLOW / RED rules from Parts 2 and 5 of the source brief.
Each evaluator returns one of "green", "yellow", "red", or "unknown".
"""

from __future__ import annotations

from typing import Optional

GREEN, YELLOW, RED, UNKNOWN = "green", "yellow", "red", "unknown"

EMOJI = {GREEN: "🟢", YELLOW: "🟡", RED: "🔴", UNKNOWN: "⚪️"}
SCORE = {GREEN: 0, YELLOW: 1, RED: 2, UNKNOWN: 0}


def _yoy(value: Optional[float], green_at: float, yellow_at: float) -> str:
    """For YoY-growth-style indicators (higher = better)."""
    if value is None:
        return UNKNOWN
    if value >= green_at:
        return GREEN
    if value >= yellow_at:
        return YELLOW
    return RED


def _spread_bp(value: Optional[float], green_below: float, yellow_below: float) -> str:
    """For credit-spread-style indicators (lower = better)."""
    if value is None:
        return UNKNOWN
    if value < green_below:
        return GREEN
    if value < yellow_below:
        return YELLOW
    return RED


# Per-indicator evaluators.  Each takes the numeric reading and returns a light.

def tsmc_monthly_yoy(yoy_pct: Optional[float]) -> str:
    return _yoy(yoy_pct, green_at=25.0, yellow_at=15.0)


def sia_monthly_yoy(yoy_pct: Optional[float]) -> str:
    return _yoy(yoy_pct, green_at=30.0, yellow_at=15.0)


def wsts_3m_yoy(yoy_pct: Optional[float]) -> str:
    return _yoy(yoy_pct, green_at=30.0, yellow_at=10.0)


def dram_contract_qoq(qoq_pct: Optional[float]) -> str:
    return _yoy(qoq_pct, green_at=20.0, yellow_at=10.0)


def hyperscaler_capex_yoy(yoy_pct: Optional[float]) -> str:
    """For an individual hyperscaler: >30 green / 15-30 yellow / <15 red."""
    return _yoy(yoy_pct, green_at=30.0, yellow_at=15.0)


def big5_capex_yoy(yoy_pct: Optional[float]) -> str:
    return _yoy(yoy_pct, green_at=50.0, yellow_at=20.0)


def bbb_spread_change(bp_change_4w: Optional[float]) -> str:
    return _spread_bp(bp_change_4w, green_below=25.0, yellow_below=50.0)


def aws_growth(yoy_pct: Optional[float]) -> str:
    return _yoy(yoy_pct, green_at=25.0, yellow_at=20.0)


def gcp_growth(yoy_pct: Optional[float]) -> str:
    return _yoy(yoy_pct, green_at=50.0, yellow_at=30.0)


def msft_ai_growth(yoy_pct: Optional[float]) -> str:
    return _yoy(yoy_pct, green_at=75.0, yellow_at=40.0)


def ramp_adoption_change(pp_change_mom: Optional[float]) -> str:
    """+1pp/month or more = green / 0–1 = yellow / negative = red."""
    if pp_change_mom is None:
        return UNKNOWN
    if pp_change_mom >= 1.0:
        return GREEN
    if pp_change_mom >= 0:
        return YELLOW
    return RED


def asml_quarterly_bookings_eur_b(value: Optional[float]) -> str:
    """ASML quarterly bookings; <4 EUR-B = red, 4–6 yellow, >6 green."""
    if value is None:
        return UNKNOWN
    if value >= 6.0:
        return GREEN
    if value >= 4.0:
        return YELLOW
    return RED


# Static thresholds for indicators whose values are qualitative in the baseline.
# These are baked from the brief's late-May-2026 reading and only flip color
# if a fetcher returns a structured signal that contradicts the baseline.
BASELINE_LIGHTS: dict[str, str] = {
    # A. Hyperscaler capex — all current readings are clearly green (acceleration)
    "MSFT_CAPEX": GREEN,
    "GOOGL_CAPEX": GREEN,
    "AMZN_CAPEX": GREEN,
    "META_CAPEX": YELLOW,           # capex/revenue 54%, stock punished post-raise
    "ORCL_CAPEX": YELLOW,           # capex/revenue 86%, fully debt-funded
    "BIG5_TOTAL": GREEN,
    "CAPEX_REVENUE_RATIO": YELLOW,  # 4-of-5 above dotcom-era highs
    "BOND_ISSUANCE": YELLOW,        # 4x prior baseline = funding crack

    # B. AI revenue
    "MSFT_AI_RUN_RATE": GREEN,
    "GOOGLE_CLOUD": GREEN,
    "AWS": GREEN,
    "META_AI_ROI": YELLOW,          # no separate disclosure + 54% capex/rev

    # C. AI labs
    "OPENAI": GREEN,
    "ANTHROPIC": GREEN,
    "OTHERS": GREEN,
    "RAMP_INDEX": GREEN,

    # D. Semi industry
    "WSTS": GREEN,
    "SIA": GREEN,                   # +79.2% YoY
    "TSMC": YELLOW,                 # +17.5% YoY — inside the warning band per brief
    "SK_HYNIX": GREEN,
    "SAMSUNG_DS": GREEN,
    "MICRON": GREEN,
    "NVDA_DC": GREEN,
    "ASML": GREEN,
    "WFE": YELLOW,                  # AMAT lagging at -2.1% YoY

    # E. GPU / HBM
    "GPU_LEAD_TIMES": GREEN,
    "HBM_CONTRACT": GREEN,
    "DRAM_CONTRACT": GREEN,         # Q2 +58–63% QoQ
    "NAND": GREEN,

    # F. Stocks
    "SOX": YELLOW,                  # within 3% of 52-wk high — trim band
    "SOXX_ETF": YELLOW,
    "SINGLES": GREEN,
    "ETF_FLOWS": GREEN,

    # G. Power
    "INTERCONNECT": RED,            # queue down 12% YoY, completion rate 14%
    "IEA": GREEN,
    "PPA": GREEN,

    # H. Efficiency
    "FRONTIER_INTELLIGENCE": GREEN,
    "TOKEN_COST": GREEN,
    "OPEN_SOURCE": YELLOW,          # closing gap is a structural API-pricing risk

    # I. Enterprise
    "RAMP": GREEN,
    "AI_SAAS": GREEN,
    "MCKINSEY_STANFORD": GREEN,

    # J. Macro / policy
    "EXPORT_CONTROL": RED,          # Nvidia $4.5B charge, Blackwell still blocked
    "CHIPS_ACT": YELLOW,            # expiry end-2026 unresolved
    "FED": YELLOW,                  # spreads tight but at 1998 lows = fragile
}
