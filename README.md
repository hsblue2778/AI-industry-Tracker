# AI / Semi Cycle Tracker

개인투자자용 AI/반도체 사이클 추적 대시보드. 하이퍼스케일러 CapEx → 반도체 주문 → AI 매출
풀체인을 무료 데이터 소스(SEC EDGAR, FRED, yfinance, TSMC IR, SIA, TrendForce, Ramp,
Artificial Analysis, Google News RSS)로부터 자동 수집하고, 임계치 기반 신호등(🟢🟡🔴)과
종합 진단(ACCELERATING / WARNING / TOP-OF-CYCLE)을 한 페이지에 표시합니다.

## 빠른 실행

```bash
pip install -r requirements.txt
streamlit run app.py
```

브라우저가 자동으로 `http://localhost:8501` 을 엽니다. 우측 상단의 **🔄 새로고침
(Refresh)** 버튼을 누르면 **버튼을 누른 시간 기준**으로 모든 라이브 소스를 재페치합니다.

## 선택적 환경 변수

| 변수 | 용도 |
|---|---|
| `FRED_API_KEY` | FRED API 키 (https://fred.stlouisfed.org/docs/api/api_key.html — 무료). 설정 시 BBB OAS / FEDFUNDS / 10Y2Y / NASDAQSOX 라이브 활성. |
| `TRACKER_USER_AGENT` | SEC EDGAR가 요구하는 User-Agent. 기본 식별자 사용 가능. |

```bash
export FRED_API_KEY=your_key_here
streamlit run app.py
```

## 무엇이 라이브이고 무엇이 baseline인가

| 소스 | 라이브 방법 | 신뢰도 |
|---|---|---|
| Yahoo Finance (`^SOX`, NVDA, TSM, ASML, SK Hynix, Samsung, ETF) | `yfinance` 라이브러리 | ★★★★ (간헐 중단 가능) |
| SEC EDGAR XBRL (Big 5 하이퍼스케일러 CapEx) | `data.sec.gov` companyconcept API | ★★★★ (10 req/sec cap) |
| FRED (BBB OAS, FEDFUNDS, 10Y2Y) | FRED API (키 필요) | ★★★★★ |
| TSMC IR (월간 매출 릴리스) | HTML 스크래핑 | ★★★ |
| SIA (월간 칩 매출) | HTML 스크래핑 | ★★★ |
| TrendForce 프레스 | HTML 스크래핑 | ★★★ |
| Ramp AI Index | HTML 스크래핑 | ★★★ |
| Artificial Analysis | HTML 스크래핑 (자주 막힘) | ★★ |
| Google News RSS (정책, 본드 발행, PPA, ARR 헤드라인) | `feedparser` | ★★★★ |

라이브 페치 실패 시 자동으로 **late-May-2026 baseline 스냅샷**(`tracker/baseline.py`)으로
폴백하며, 카드 우측 하단에 `📁 baseline` 배지가 표시됩니다. 성공 시 `🟢 live ·
HH:MM:SS` 배지가 표시됩니다.

## 임계치 / 결정 규칙

```
0–1 red    →  🟢 ACCELERATING   (반도체/AI 비중확대 유지)
2–3 red    →  🟡 WARNING        (포지션 ~25% 축소)
4+ red OR  →  🔴 TOP-OF-CYCLE   (언더웨이트 전환)
하이퍼스케일러 어느 한 곳의 CapEx *컷*
```

세부 임계치는 `tracker/traffic_light.py`에 코드로 인코딩되어 있어 누구나 inline 편집 가능.

## Streamlit Cloud 배포 (선택)

1. 이 리포지토리를 GitHub에 푸시 (이미 완료).
2. https://share.streamlit.io 에 GitHub 계정으로 로그인.
3. **New app** → 이 리포 / 브랜치 / `app.py` 선택 → Deploy.
4. (선택) Settings → Secrets 에 `FRED_API_KEY` 추가.

무료 티어로 누구나 접속 가능한 공개 URL이 생성됩니다.

## 파일 구조

```
.
├── app.py                  # Streamlit 메인 페이지 (UI + 새로고침 + 종합 진단)
├── requirements.txt
├── README.md
└── tracker/
    ├── baseline.py         # late-May-2026 baseline 스냅샷 (~40개 지표)
    ├── traffic_light.py    # 임계치 → 🟢🟡🔴 매핑
    ├── composite.py        # 종합 진단 (ACCELERATING / WARNING / TOP-OF-CYCLE)
    └── fetchers/           # 라이브 소스 모듈
        ├── market.py       # yfinance
        ├── edgar.py        # SEC EDGAR XBRL
        ├── fred.py         # FRED API
        ├── tsmc.py         # pr.tsmc.com
        ├── sia.py          # semiconductors.org
        ├── trendforce.py   # trendforce.com/presscenter
        ├── ramp.py         # ramp.com/leading-indicators
        ├── aa.py           # artificialanalysis.ai
        └── news.py         # Google News RSS
```

## 면책

이 대시보드는 **연구 목적의 정보 종합**입니다. 투자 자문이 아니며, 무료 데이터 소스의
정확성·완전성·시의성을 보장하지 않습니다. Baseline 수치는 작성 시점(2026-05-21)의
공개 자료를 종합한 것이며, 모델 출시·정책 변경·기업 공시에 따라 빠르게 진부화될 수
있습니다. 실제 매매 결정 전에는 1차 자료를 직접 확인하세요.
