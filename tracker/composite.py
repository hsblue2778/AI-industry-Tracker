"""Composite cycle diagnosis from the per-indicator traffic lights.

Decision table from Part 5 of the source brief:
- 0–1 reds                          → ACCELERATING (continue overweight)
- 2–3 reds (esp. TSMC or capex cut) → WARNING       (trim ~25%)
- 4+ reds OR any capex cut          → TOP-OF-CYCLE  (cut to underweight)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from . import traffic_light as tl


@dataclass
class Verdict:
    label: str
    emoji: str
    posture: str
    rationale: str
    green: int
    yellow: int
    red: int


def diagnose(lights: dict[str, str]) -> Verdict:
    green = sum(1 for v in lights.values() if v == tl.GREEN)
    yellow = sum(1 for v in lights.values() if v == tl.YELLOW)
    red = sum(1 for v in lights.values() if v == tl.RED)

    critical_red = {"TSMC", "MSFT_CAPEX", "GOOGL_CAPEX", "AMZN_CAPEX", "META_CAPEX", "ORCL_CAPEX"}
    has_capex_cut = any(lights.get(k) == tl.RED for k in critical_red)

    if red >= 4 or has_capex_cut:
        return Verdict(
            label="TOP-OF-CYCLE",
            emoji="🔴",
            posture="언더웨이트로 전환 — 시스템이 설계된 사이클-톱 신호",
            rationale=(
                "Red indicators ≥4 or a hyperscaler CapEx cut detected. "
                "Per Part 5 of the brief this is the threshold-crossing case for cutting to underweight."
            ),
            green=green, yellow=yellow, red=red,
        )

    if red >= 2:
        return Verdict(
            label="WARNING",
            emoji="🟡",
            posture="포지션 ~25% 축소",
            rationale=(
                f"Red indicators {red}; yellow {yellow}. "
                "Trim per Part 5 decision rule, especially if any are TSMC monthly or a CapEx guide change."
            ),
            green=green, yellow=yellow, red=red,
        )

    return Verdict(
        label="ACCELERATING",
        emoji="🟢",
        posture="반도체/AI 비중확대 유지",
        rationale=(
            f"Red {red} / yellow {yellow} / green {green}. "
            "Cycle is still in clear acceleration; demand-pull (RPO, AI revenue, HBM allocation) "
            "outpaces supply across the chain."
        ),
        green=green, yellow=yellow, red=red,
    )


def summarize_cracks(lights: dict[str, str]) -> list[str]:
    """List currently yellow/red indicators with their key (for the header band)."""
    out: list[str] = []
    for k, v in lights.items():
        if v in (tl.YELLOW, tl.RED):
            out.append(f"{tl.EMOJI[v]} {k}")
    return out
