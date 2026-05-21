"""AI / Semi Cycle Tracker — Streamlit homepage.

Run:
    pip install -r requirements.txt
    streamlit run app.py

Press '🔄 새로고침 (Refresh)' to re-fetch every live source against the moment
the button is pressed. Per-card 'fetched_at' timestamps are updated only when
the underlying source returned successfully; failed fetches fall through to
the late-May-2026 baseline snapshot in tracker/baseline.py.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

import streamlit as st

from tracker import baseline as B
from tracker import composite, traffic_light as tl
from tracker.fetchers import (
    aa as aa_fetch,
    edgar as edgar_fetch,
    fred as fred_fetch,
    market as market_fetch,
    news as news_fetch,
    ramp as ramp_fetch,
    sia as sia_fetch,
    trendforce as tf_fetch,
    tsmc as tsmc_fetch,
)


# ───────────────────────────────────────────────────────────── page setup ──
st.set_page_config(
    page_title="AI / Semi Cycle Tracker",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ─────────────────────────────────────────────────────── cached fetchers ──
@st.cache_data(ttl=600, show_spinner=False)
def _market(): return market_fetch.fetch()

@st.cache_data(ttl=1800, show_spinner=False)
def _edgar():  return edgar_fetch.fetch()

@st.cache_data(ttl=1800, show_spinner=False)
def _fred():   return fred_fetch.fetch()

@st.cache_data(ttl=3600, show_spinner=False)
def _tsmc():   return tsmc_fetch.fetch()

@st.cache_data(ttl=3600, show_spinner=False)
def _sia():    return sia_fetch.fetch()

@st.cache_data(ttl=3600, show_spinner=False)
def _tf():     return tf_fetch.fetch()

@st.cache_data(ttl=3600, show_spinner=False)
def _ramp():   return ramp_fetch.fetch()

@st.cache_data(ttl=3600, show_spinner=False)
def _aa():     return aa_fetch.fetch()

@st.cache_data(ttl=1800, show_spinner=False)
def _news():   return news_fetch.fetch()


def refresh_now() -> None:
    """Clear every cache and re-run from scratch."""
    st.cache_data.clear()
    st.session_state["last_refresh"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    st.rerun()


# ───────────────────────────────────────────────────────────────── header ──
if "last_refresh" not in st.session_state:
    st.session_state["last_refresh"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

top_l, top_r = st.columns([4, 1])
with top_l:
    st.title("AI / 반도체 사이클 트래커")
    st.caption(
        "Individual Investor Edition · 하이퍼스케일러 CapEx → 반도체 주문 → AI 매출의 풀체인 추적"
    )
with top_r:
    if st.button("🔄 새로고침 (Refresh)", use_container_width=True, type="primary"):
        refresh_now()
    st.markdown(
        f"<div style='text-align:right;font-size:0.85em;color:#666;'>"
        f"마지막 새로고침<br><b>{st.session_state['last_refresh']}</b>"
        f"</div>",
        unsafe_allow_html=True,
    )

# ─────────────────────────────────────────────────────── compute lights ──
lights: dict[str, str] = dict(tl.BASELINE_LIGHTS)

# overlay live signals where available
market_live = _market()

# refine SOX light from live close vs 52-wk high
if market_live.get("live"):
    sox = market_live["value"].get("^SOX", {})
    close = sox.get("close")
    high = sox.get("high_52w")
    if close and high and high > 0:
        ratio = close / high
        if ratio >= 0.97:
            lights["SOX"] = tl.YELLOW
        elif ratio >= 0.90:
            lights["SOX"] = tl.GREEN
        else:
            lights["SOX"] = tl.YELLOW if ratio > 0.80 else tl.RED

# FRED BBB spread refinement
fred_live = _fred()
if fred_live.get("live"):
    bbb = fred_live["value"].get("BAMLC0A4CBBB", {})
    ch = bbb.get("change_4w")
    if ch is not None:
        lights["FED"] = tl.bbb_spread_change(ch * 100.0)  # FRED returns pct (e.g. 1.2 = 120bp)

# EDGAR hyperscaler capex refinement (YoY% per ticker)
edgar_live = _edgar()
if edgar_live.get("live"):
    mapping = {
        "MSFT_CAPEX": "MSFT", "GOOGL_CAPEX": "GOOGL", "AMZN_CAPEX": "AMZN",
        "META_CAPEX": "META", "ORCL_CAPEX": "ORCL",
    }
    for light_key, ticker in mapping.items():
        rec = edgar_live["value"].get(ticker, {})
        yoy = rec.get("yoy_pct")
        if yoy is not None:
            lights[light_key] = tl.hyperscaler_capex_yoy(yoy)

verdict = composite.diagnose(lights)


# ───────────────────────────────────────────────────────── diagnosis band ──
st.divider()
v = verdict
band_color = {"green": "#1f9d55", "yellow": "#d69e2e", "red": "#c53030"}.get(
    {"ACCELERATING": "green", "WARNING": "yellow", "TOP-OF-CYCLE": "red"}[v.label], "#444"
)

st.markdown(
    f"""
    <div style="
        border-left: 6px solid {band_color};
        padding: 12px 18px;
        background: #fafafa;
        border-radius: 6px;
        margin-bottom: 8px;">
      <div style="font-size:1.4em;font-weight:700;">
        {v.emoji} 현재 진단: <span style="color:{band_color}">{v.label}</span>
      </div>
      <div style="color:#555;margin-top:4px;">{v.posture}</div>
      <div style="color:#777;margin-top:6px;font-size:0.9em;">
        🟢 {v.green} &nbsp;·&nbsp; 🟡 {v.yellow} &nbsp;·&nbsp; 🔴 {v.red}
      </div>
      <div style="color:#666;margin-top:8px;font-size:0.95em;">{v.rationale}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────────────── helper: render ──
def light_badge(key: str) -> str:
    return tl.EMOJI[lights.get(key, tl.UNKNOWN)]


def status_chip(live_data: dict[str, Any] | None) -> str:
    if live_data is None:
        return "📁 baseline"
    if live_data.get("live"):
        ts = live_data.get("fetched_at", "")
        return f"🟢 live · {ts.split('T')[1][:8] if 'T' in ts else ''}"
    err = live_data.get("error", "")
    return f"📁 baseline · {err[:60]}"


def card(light_key: str, b: dict, live: dict | None = None, extra_md: str = "") -> None:
    with st.container(border=True):
        col1, col2 = st.columns([1, 6])
        with col1:
            st.markdown(f"<div style='font-size:2em'>{light_badge(light_key)}</div>",
                        unsafe_allow_html=True)
        with col2:
            st.markdown(f"**{b.get('name_ko', light_key)}** · _{b.get('name_en', '')}_")
            st.markdown(f"**{b.get('value', '—')}**")
            for field in ("yoy", "guide_2026", "context", "quote", "backlog",
                          "breakdown", "ds", "ytd", "q1", "op_margin", "hbm",
                          "transition", "networking", "china_caveat", "wfe_2026",
                          "trajectory", "stock_reaction", "by_region",
                          "aws", "bond", "capex", "forecast_2026", "actual_2025",
                          "range_52w", "caveat"):
                if field in b and b[field]:
                    st.markdown(f"<span style='color:#555;font-size:0.92em;'>"
                                f"• {b[field]}</span>",
                                unsafe_allow_html=True)
            if extra_md:
                st.markdown(extra_md)
            if "threshold" in b:
                st.markdown(f"<span style='color:#888;font-size:0.85em;'>"
                            f"🎯 임계치: {b['threshold']}</span>",
                            unsafe_allow_html=True)
            st.markdown(f"<span style='color:#999;font-size:0.8em;'>"
                        f"📡 {b.get('source','')} · {status_chip(live)}"
                        f"</span>",
                        unsafe_allow_html=True)


# ───────────────────────────────────────── A. Hyperscaler CapEx 섹션 ──────
st.divider()
st.subheader("A. 하이퍼스케일러 CapEx · Hyperscaler Capex")

cols = st.columns(2)
keys_a = [
    ("MSFT_CAPEX", "MSFT"), ("GOOGL_CAPEX", "GOOGL"),
    ("AMZN_CAPEX", "AMZN"), ("META_CAPEX", "META"),
    ("ORCL_CAPEX", "ORCL"),
]
for i, (light_k, baseline_k) in enumerate(keys_a):
    with cols[i % 2]:
        live = None
        if edgar_live.get("live"):
            rec = edgar_live["value"].get(baseline_k, {})
            if "error" not in rec:
                live = {
                    "live": True,
                    "fetched_at": edgar_live["fetched_at"],
                    "error": "",
                }
                extra = (
                    f"<span style='color:#0a7;font-size:0.9em;'>"
                    f"📊 EDGAR latest: ${rec['latest_usd']/1e9:.2f}B "
                    f"({rec.get('latest_fp','')} {rec.get('latest_fy','')}) "
                    f"· YoY {rec.get('yoy_pct',0):.1f}%</span>"
                ) if rec.get("latest_usd") else ""
                card(light_k, B.HYPERSCALER_CAPEX[baseline_k], live=live, extra_md=extra)
                continue
        card(light_k, B.HYPERSCALER_CAPEX[baseline_k])

# Two summary cards
with st.container(border=True):
    st.markdown(f"### {light_badge('BIG5_TOTAL')} Big 5 합산 2026 CapEx")
    b = B.HYPERSCALER_CAPEX["BIG5_TOTAL"]
    st.markdown(f"**{b['value']}** · {b['yoy']}")
    st.caption(f"🎯 {b['threshold']}")
    st.caption(f"📡 {b['source']}")

with st.container(border=True):
    st.markdown(f"### {light_badge('BOND_ISSUANCE')} 하이퍼스케일러 채권 발행")
    b = B.HYPERSCALER_CAPEX["BOND_ISSUANCE"]
    st.markdown(f"**{b['value']}**")
    st.markdown(f"<span style='color:#555;'>{b['context']}</span>", unsafe_allow_html=True)
    st.caption(f"🎯 {b['threshold']}")
    st.caption(f"📡 {b['source']}")
    if fred_live.get("live"):
        bbb = fred_live["value"].get("BAMLC0A4CBBB", {})
        if "error" not in bbb:
            st.success(
                f"FRED live · BBB OAS {bbb.get('latest',0):.2f}% "
                f"(as of {bbb.get('latest_date','')}) · "
                f"4-week change {bbb.get('change_4w',0):+.3f} pp"
            )

# ───────────────────────────────────── B. AI Revenue ─────────────────────
st.divider()
st.subheader("B. AI 매출 공시 · AI Revenue Disclosures")
cols = st.columns(2)
for i, k in enumerate(["MSFT_AI_RUN_RATE", "GOOGLE_CLOUD", "AWS", "META_AI_ROI"]):
    with cols[i % 2]:
        card(k, B.AI_REVENUE[k])

# ───────────────────────────────────── C. AI Labs ────────────────────────
st.divider()
st.subheader("C. AI 랩 ARR · AI Lab Metrics")

ramp_live = _ramp()

cols = st.columns(2)
for i, k in enumerate(["OPENAI", "ANTHROPIC", "OTHERS", "RAMP_INDEX"]):
    with cols[i % 2]:
        live = ramp_live if k == "RAMP_INDEX" else None
        card(k, B.AI_LABS[k], live=live)
        if k == "RAMP_INDEX" and ramp_live.get("live"):
            pcts = ramp_live.get("percentages", [])
            if pcts:
                st.caption(f"🟢 Ramp live · 발견된 수치: {', '.join(pcts[:6])}")

# ───────────────────────────────────── D. Semiconductor Industry ─────────
st.divider()
st.subheader("D. 반도체 산업 · Semiconductor Industry")

tsmc_live = _tsmc()
sia_live  = _sia()

cols = st.columns(2)
order_d = ["WSTS", "SIA", "TSMC", "SK_HYNIX", "SAMSUNG_DS", "MICRON", "NVDA_DC", "ASML", "WFE"]
for i, k in enumerate(order_d):
    with cols[i % 2]:
        live = None
        extra = ""
        if k == "TSMC" and tsmc_live.get("live"):
            live = tsmc_live
            extra = (
                f"<span style='color:#0a7;font-size:0.9em;'>"
                f"📰 TSMC IR 최신 릴리스: {tsmc_live['value']}</span>"
            )
        elif k == "SIA" and sia_live.get("live"):
            live = sia_live
            extra = (
                f"<span style='color:#0a7;font-size:0.9em;'>"
                f"📰 SIA 최신 릴리스: {sia_live['value']}</span>"
            )
        card(k, B.SEMI_INDUSTRY[k], live=live, extra_md=extra)

# ───────────────────────────────────── E. GPU / HBM ──────────────────────
st.divider()
st.subheader("E. GPU / HBM 수급 · GPU / HBM Supply-Demand")

tf_live = _tf()

cols = st.columns(2)
for i, k in enumerate(["GPU_LEAD_TIMES", "HBM_CONTRACT", "DRAM_CONTRACT", "NAND"]):
    with cols[i % 2]:
        live = tf_live if k in ("HBM_CONTRACT", "DRAM_CONTRACT", "NAND") else None
        card(k, B.GPU_HBM[k], live=live)

if tf_live.get("live") and tf_live.get("headlines"):
    with st.expander("📰 TrendForce 최신 메모리 헤드라인", expanded=False):
        for h in tf_live["headlines"][:8]:
            st.markdown(f"- [{h['title']}]({h.get('url') or '#'})")

# ───────────────────────────────────── F. Stocks & Valuation ─────────────
st.divider()
st.subheader("F. 주가 · 밸류에이션 · Stock Market / Valuation")

if market_live.get("live"):
    import pandas as pd
    rows = []
    for tk, rec in market_live["value"].items():
        if "error" in rec:
            continue
        rows.append({
            "Ticker": tk,
            "Name": rec.get("label", ""),
            "Close": rec.get("close"),
            "Day %": rec.get("pct_change"),
            "52w High": rec.get("high_52w"),
            "52w Low":  rec.get("low_52w"),
            "As of": rec.get("as_of", "")[:10],
        })
    if rows:
        df = pd.DataFrame(rows)
        st.dataframe(
            df.style.format({
                "Close":     "{:,.2f}",
                "Day %":     "{:+.2f}%",
                "52w High":  "{:,.2f}",
                "52w Low":   "{:,.2f}",
            }),
            use_container_width=True, hide_index=True,
        )
    st.caption(f"📡 {market_live['source']} · fetched {market_live['fetched_at']}")
else:
    st.warning(f"yfinance 라이브 실패 — baseline 사용. ({market_live.get('error','')})")

cols = st.columns(2)
for i, k in enumerate(["SOX", "SOXX_ETF", "SINGLES", "ETF_FLOWS"]):
    with cols[i % 2]:
        card(k, B.STOCKS[k])

# ───────────────────────────────────── G. Power / Infra ──────────────────
st.divider()
st.subheader("G. 전력 · 인프라 병목 · Power / Infrastructure Bottlenecks")
cols = st.columns(2)
for i, k in enumerate(["INTERCONNECT", "IEA", "PPA"]):
    with cols[i % 2]:
        card(k, B.POWER_INFRA[k])

# ───────────────────────────────────── H. Efficiency ─────────────────────
st.divider()
st.subheader("H. 효율성 · 수요 파괴 신호 · Efficiency / Demand-Destruction Signals")

aa_live = _aa()
cols = st.columns(2)
for i, k in enumerate(["FRONTIER_INTELLIGENCE", "TOKEN_COST", "OPEN_SOURCE"]):
    with cols[i % 2]:
        live = aa_live if k in ("FRONTIER_INTELLIGENCE", "OPEN_SOURCE") else None
        card(k, B.EFFICIENCY[k], live=live)
if aa_live.get("live") and aa_live.get("mentions"):
    with st.expander("📰 Artificial Analysis 페이지에서 발견된 모델 멘션", expanded=False):
        for m in aa_live["mentions"]:
            st.markdown(f"- {m}")

# ───────────────────────────────────── I. Enterprise ─────────────────────
st.divider()
st.subheader("I. 기업 AI 도입 · Enterprise AI Adoption")
cols = st.columns(2)
for i, k in enumerate(["RAMP", "AI_SAAS", "MCKINSEY_STANFORD"]):
    with cols[i % 2]:
        card(k, B.ENTERPRISE[k])

# ───────────────────────────────────── J. Macro / Policy ─────────────────
st.divider()
st.subheader("J. 매크로 · 정책 · Macro / Policy")
cols = st.columns(2)
for i, k in enumerate(["EXPORT_CONTROL", "CHIPS_ACT", "FED"]):
    with cols[i % 2]:
        card(k, B.MACRO_POLICY[k])
        if k == "FED" and fred_live.get("live"):
            for sid in ("FEDFUNDS", "T10Y2Y"):
                rec = fred_live["value"].get(sid, {})
                if "error" not in rec:
                    st.caption(
                        f"FRED {sid}: {rec.get('latest',0):.2f}% "
                        f"(as of {rec.get('latest_date','')}, "
                        f"4w Δ {rec.get('change_4w',0):+.3f})"
                    )

# ───────────────────────────────────── News stream ────────────────────────
st.divider()
st.subheader("📰 최신 뉴스 스트림 · Latest News Stream (Google News RSS)")
news_live = _news()
if news_live.get("live"):
    topics = {
        "bond_issuance":  "💵 채권 발행 · Bond issuance",
        "ppa":            "⚡ PPA · 전력구매계약",
        "export_control": "🚫 수출 통제 · Export controls",
        "chips_act":      "🏛️ CHIPS Act",
        "anthropic_arr":  "🤖 Anthropic ARR",
        "openai_arr":     "🤖 OpenAI ARR",
        "hbm":            "🧠 HBM",
        "tsmc":           "🏭 TSMC",
    }
    for key, label in topics.items():
        items = news_live["value"].get(key, [])
        if items and "error" not in items[0]:
            with st.expander(f"{label} ({len(items)})", expanded=False):
                for it in items:
                    src = f" — _{it.get('source','')}_" if it.get('source') else ""
                    st.markdown(f"- [{it.get('title','')}]({it.get('link','')}){src}")
    st.caption(f"📡 fetched {news_live['fetched_at']}")
else:
    st.info(f"뉴스 RSS 페치 실패 — {news_live.get('error','')}")


# ───────────────────────────────────── 종합 진단 패널 ─────────────────────
st.divider()
st.subheader("📘 종합 진단 · Diagnosis")

st.markdown(f"#### {B.DIAGNOSIS['verdict']}")
st.write(B.DIAGNOSIS["summary"])

st.markdown("**관찰된 균열 (Cracks):**")
for c in B.DIAGNOSIS["cracks"]:
    st.markdown(f"- {c}")

st.markdown("**개인투자자 포지셔닝 (research view, not advice):**")
for p in B.DIAGNOSIS["posture"]:
    st.markdown(f"- {p}")

with st.expander("📋 Part 1 — 기존 솔루션 비교 (왜 직접 빌드?)", expanded=False):
    st.markdown(
        """
**무료 / 저비용 솔루션 중 풀체인 80%+ 커버 = 없음.** 유일한 ≥80% 솔루션인 SemiAnalysis ChipBook은
"only available to institutional customers" (기관 한정 가격).

| Source | 커버리지 | 비용 | 결론 |
|---|---|---|---|
| SemiAnalysis ChipBook | 25–35p 월간 deck, 125+ 시리즈 | 기관 한정 | 유일한 ≥80% 솔루션이지만 게이트 |
| Bloomberg / Refinitiv / Visible Alpha | 전종목 + Visible Alpha 컨센 | ~$30k/년 | 과도, 페이월 |
| Koyfin / Stock Analysis | 주가, 기본 재무 | 무료 ~ $39/월 | CapEx 세분화 없음, 아시아 월간 없음 |
| **WSTS · SIA · TSMC IR · TrendForce 무료 프레스 · SEC EDGAR · Ramp · Artificial Analysis · IEA · LBNL** | — | 무료 | 이 조합으로 ChipBook의 ~85% 달성 |
| Sacra | OpenAI/Anthropic ARR | 무료 + 유료 | 최고의 무료 사적 회사 매출 정보 |
| Stratechery | 정성적 코멘트 | $15/월 | 정량 데이터 없음 |

→ **이 대시보드가 그 조합을 자동화한다.**
        """
    )

with st.expander("🧭 임계치 운영 가이드 (Decision thresholds)", expanded=False):
    st.markdown(
        """
- **0–1 red 지표**: 반도체/AI 비중확대 유지
- **2–3 red 지표 (특히 TSMC 또는 하이퍼스케일러 CapEx 컷이 포함되면)**: 포지션 ~25% 축소
- **4+ red 지표 또는 어떤 하이퍼스케일러든 CapEx 컷 발표**: 언더웨이트로 전환 — 이 시스템이 잡으려는 사이클-톱 신호

**가장 빠른 하드 데이터포인트**:
1. TSMC 월간 매출 (매월 10일, 10일 시차) — 가장 빠른 하드 데이터
2. SK하이닉스 / 삼성 분기 콜의 HBM 코멘트 (특히 "supply equals demand" 또는 "inventory build" 멘션)
3. 어떤 하이퍼스케일러의 CapEx 가이드 *컷* (단순 둔화가 아닌 인하)
4. FRED BAMLC0A4CBBB (BBB IG OAS) — 4주 +50bp 이상 와이드닝 = 자금조달 제약
5. 다음 ORCL / META 본드 가격 — 동급 IG 대비 +150bp 와이드 = CapEx 1–2분기 내 회수
        """
    )

with st.expander("⚠️ Caveats / 한계", expanded=False):
    st.markdown(
        """
- **데이터 지연**: WSTS/SIA ~30일, 하이퍼스케일러 CapEx ~30–45일, TSMC 월간 ~10일 지연
- **Anthropic ARR은 gross (net 아님)**: OpenAI CRO 내부 메모 — $30B 수치가 클라우드 파트너 패스스루로 ~$8B 부풀려졌을 가능성. S-1 공시 전까지 ±20% 불확실성
- **무료 API는 비공식**: yfinance는 Yahoo 스크래핑이라 간헐 중단; 대체로 Alpha Vantage 무료 (25 req/일) 또는 FMP 무료 가능
- **SemiAnalysis 구독이 골드 스탠다드**: 이 무료 파이프라인은 ~85%이지만 AI Accelerator Model, Datacenter Model, 시설별 5,000+ 데이터센터 DB는 미제공
- **베어 케이스는 반증되지 않음**: AI 매출은 실재 & 빠르게 성장 중이지만, $725B CapEx에 대한 *ROIC*는 2027–2028 감가상각 사이클 완료 전까지 미확정. 리스크는 수요 붕괴가 아니라 ROIC 실망 — 2H 2026부터 주시해야 할 2027 스토리
- **전망은 전망**: IEA 2030 전력 수요, UBS $230–240B 하이퍼스케일러 본드 발행 전망, McKinsey 생산성 주장 — 시나리오이지 데이터 아님
- **Nvidia 네트워킹 비중**: 흔히 인용되는 "DC 매출의 ~25%"는 과장; Q1 FY2027 실제는 $14.8B / $75.2B ≈ 19.7%
        """
    )

# Footer
st.markdown(
    f"<div style='text-align:center;color:#999;font-size:0.85em;margin-top:30px;'>"
    f"AI / Semi Cycle Tracker · baseline as of {B.BASELINE_AS_OF} · "
    f"refreshed at {st.session_state['last_refresh']}"
    f"</div>",
    unsafe_allow_html=True,
)
