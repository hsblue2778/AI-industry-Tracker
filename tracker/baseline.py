"""
Late-May-2026 baseline snapshot of every indicator in the source document.

These values are used as the displayed "fallback" whenever a live fetcher
fails (rate limit, network block, parse error, etc.) so the dashboard
always renders a complete picture instead of empty cells.

All numbers and quotes here are reproduced from the user's research brief.
"""

from __future__ import annotations

BASELINE_AS_OF = "2026-05-21"

HYPERSCALER_CAPEX = {
    "MSFT": {
        "name_ko": "마이크로소프트 CapEx",
        "name_en": "Microsoft cash capex",
        "value": "$30.88B (FQ3 2026 / 캘린더 Q1)",
        "yoy": "+84% YoY",
        "guide_2026": "~$190B",
        "source": "SEC EDGAR CIK 0000789019 (10-Q)",
        "threshold": "YoY >+30% acceleration / <+15% 경고 / 가이드 컷 = 감속",
    },
    "GOOGL": {
        "name_ko": "알파벳 CapEx",
        "name_en": "Alphabet capex",
        "value": "$35.67B (Q1 2026)",
        "yoy": ">2× YoY",
        "guide_2026": "$180–190B (상향)",
        "backlog": "Google Cloud backlog ~$460B (QoQ 거의 2배)",
        "source": "SEC EDGAR CIK 0001652044",
        "threshold": "CapEx/Cloud-RPO 비율 — RPO 증가 < CapEx 증가가 2분기 지속 = 경고",
    },
    "AMZN": {
        "name_ko": "아마존 CapEx",
        "name_en": "Amazon capex",
        "value": "$44.2B (Q1 2026)",
        "guide_2026": "~$200B (Kuiper/Leo, Globalstar 포함)",
        "aws": "AWS Q1 2026 $37.59B, +28% YoY (15분기 만의 최고 성장)",
        "source": "SEC EDGAR CIK 0001018724",
        "threshold": "AWS 성장 <25% & CapEx 증가 = 경고; >25% 지속 = 가속 확인",
    },
    "META": {
        "name_ko": "메타 CapEx",
        "name_en": "Meta capex",
        "value": "$20B (Q1 2026, vs $13B Q1 2025)",
        "guide_2026": "$125–145B (상향, 종전 $115–135B)",
        "stock_reaction": "가이드 상향 직후 주가 ~6% 하락",
        "source": "SEC EDGAR CIK 0001326801",
        "threshold": "CapEx/매출 ~54% — AI 매출 공시 없이 추가 상향 시 포지션 축소",
    },
    "ORCL": {
        "name_ko": "오라클 CapEx",
        "name_en": "Oracle capex",
        "value": "CapEx/매출 ~86% (테크 최고)",
        "bond": "2월 2일 $25B 8-트랜치 채권, 주문 $129B; 2026년 총 $45–50B 조달 계획",
        "source": "SEC EDGAR CIK 0001341439",
        "threshold": "다음 회사채 발행이 동급 IG 대비 >150bp 와이드 = 1–2분기 내 CapEx 회수 시그널",
    },
    "BIG5_TOTAL": {
        "name_ko": "Big 5 합산 2026 CapEx",
        "name_en": "Big 5 combined 2026 capex",
        "value": "~$700–725B (CreditSights는 Oracle 포함 ~$750B)",
        "yoy": "+77% YoY (FT 집계, Tom's Hardware 인용)",
        "source": "각사 IR + FT/CreditSights 집계",
        "threshold": "합산 YoY >+50% 피크 가속 / +20–40% 중기 / <+15% 감속 경고",
    },
    "CAPEX_REVENUE_RATIO": {
        "name_ko": "CapEx/매출 비율 (2026E)",
        "name_en": "Capex/Revenue ratios",
        "value": "ORCL 86%, META 54%, MSFT 47%, GOOGL 46%, AMZN 25%",
        "context": "닷컴 시기 통신사 최고치 ~30% — 그 위로 4개 종목이 이미 진입",
        "source": "CreditSights",
        "threshold": "AI 매출 전환 속도가 비율을 따라가지 못하면 ROIC 실망",
    },
    "BOND_ISSUANCE": {
        "name_ko": "하이퍼스케일러 채권 발행",
        "name_en": "Hyperscaler bond issuance",
        "value": "AMZN/GOOG/META/MSFT/ORCL 합계 $121B (2025 발행)",
        "context": "2020–2024 평균 $28B/년 → 4배 이상; 알파벳 Q1 2026 자체 $31.1B (100년 만기 century bond 포함); 메타 $30B + ~$27B SPV; 1월 2026 美 IG 발행 $208.4B (역대 6번째로 $200B 돌파)",
        "source": "BofA Securities (Jan 9, 2026), Bloomberg (Jan 30, 2026), Alphabet 8-K",
        "threshold": "FRED BAMLC0A4CBBB: 4주간 >50bp 와이드닝 = 자금조달 제약 신호",
    },
}

AI_REVENUE = {
    "MSFT_AI_RUN_RATE": {
        "name_ko": "MS AI 런레이트",
        "name_en": "Microsoft AI run rate",
        "value": "$37B annualized",
        "yoy": "+123% YoY",
        "context": "Azure 전체 Q1 2026 mid-30%대 성장; 커머셜 RPO $627B (≈2× YoY)",
        "source": "FQ3 2026 콜 (Satya Nadella)",
        "threshold": "YoY <+75% = 감속",
    },
    "GOOGLE_CLOUD": {
        "name_ko": "구글 클라우드 매출",
        "name_en": "Google Cloud revenue",
        "value": "$20B (Q1 2026)",
        "yoy": "+63% YoY",
        "backlog": "GCP 커머셜 백로그 ~$460B",
        "source": "Alphabet 10-Q + 보도자료",
        "threshold": ">50% 지속 가속 / <30% 경고",
    },
    "AWS": {
        "name_ko": "AWS 매출",
        "name_en": "AWS revenue",
        "value": "$37.59B (Q1 2026)",
        "yoy": "+28% YoY (15분기 최고)",
        "context": "Trainium $20B 런레이트",
        "source": "AMZN 10-Q",
        "threshold": ">25% 가속 확인 / <20% 추론 워크로드 부진 신호",
    },
    "META_AI_ROI": {
        "name_ko": "메타 AI ROI",
        "name_en": "Meta AI infrastructure ROI",
        "value": "별도 AI 매출 비공개",
        "context": "패밀리 앱 매출/DAU, Reels CPM, Andromeda/Lattice 멘션으로 간접 추적",
        "source": "META 10-Q + 콜",
        "threshold": "CapEx/패밀리앱매출 >60% & ROI 비공시 = 포지션 축소",
    },
}

AI_LABS = {
    "OPENAI": {
        "name_ko": "OpenAI ARR",
        "name_en": "OpenAI ARR",
        "value": "$24B 런레이트 (April 2026)",
        "context": "$2B/월 (OpenAI 자체 3월 확인); 900M+ ChatGPT WAU, 50M+ 페잉; $122B 라운드 @ $852B post; 2026 현금소진 전망 ~$27B",
        "source": "Sacra (sacra.com/c/openai) + openai.com",
        "threshold": "월 매출 >$2B & 순증 지속 = 건강; 평탄화 = 컴퓨트 약정 $1.4T에 균열",
    },
    "ANTHROPIC": {
        "name_ko": "Anthropic ARR",
        "name_en": "Anthropic ARR",
        "value": "$44B (May 2026 SemiAnalysis 뉴스레터)",
        "trajectory": "2025말 $9B → 2월 $14B → 3월 $19B → 4월 $30B → 5월 $44B",
        "context": "$30B Series G @ $380B post (Feb 12, 2026); 추가 $30–50B @ $900B+ 협상 중; Claude Code $2.5B 런레이트 (Feb 2026)",
        "source": "Sacra (sacra.com/c/anthropic), SemiAnalysis",
        "threshold": "월 순증율 (현재 ~$10–14B/월) — 첫 순감 = 매출 내러티브 균열",
        "caveat": "OpenAI CRO Denise Dresser 내부 메모: $30B 수치는 클라우드 파트너 패스스루 gross 보고로 ~$8B 부풀려졌을 가능성 (±20% 불확실성)",
    },
    "OTHERS": {
        "name_ko": "기타 (xAI, Mistral, Cohere)",
        "name_en": "xAI, Mistral, Cohere",
        "value": "xAI $300B 밸류 협상, Mistral $11.7B (Series C 2025), Cohere $5.5B",
        "source": "The Information, Reuters, Sacra",
    },
    "RAMP_INDEX": {
        "name_ko": "Ramp AI Index (5월 13일)",
        "name_en": "Ramp AI Index (May 13, 2026)",
        "value": "Anthropic 34.4% (+3.8pp), OpenAI 32.3% (-2.9pp), 전체 채택 50.6% (+0.2pp)",
        "context": "첫 Anthropic 크로스오버; >50k 미국 기업 카드/송장 결제 기반",
        "source": "ramp.com/leading-indicators/ai-index-may-2026",
        "threshold": "집계 채택 ~1pp/월 상승 = 가속 / 50%+ 평탄화 = 포화 위험",
    },
}

SEMI_INDUSTRY = {
    "WSTS": {
        "name_ko": "WSTS 월간 빌링",
        "name_en": "WSTS monthly billings",
        "value": "March 2026 (최신)",
        "forecast_2026": "$975B (+25% YoY)",
        "actual_2025": "$795.6B (+26.2%)",
        "source": "wsts.org/67/Historical-Billings-Report (무료 Excel)",
        "threshold": "3개월 이동평균 YoY: >+30% 가속 / +10–25% 정상 / <+5% 감속",
    },
    "SIA": {
        "name_ko": "SIA 월간 칩 매출 (3월)",
        "name_en": "SIA monthly sales (March 2026)",
        "value": "$99.5B (+79.2% YoY, +11.5% MoM)",
        "q1_total": "Q1 2026 $298.5B (+25% QoQ)",
        "by_region": "APAC +108.5%, Americas +83.1%, China +74.8%, Europe +46.5%, Japan +7.4%",
        "quote": "John Neuffer: 'Global chip sales remain on track to reach $1 trillion in 2026.'",
        "source": "semiconductors.org",
        "threshold": "월 YoY <+30% 2개월 연속 = 톱핑 시그널",
    },
    "TSMC": {
        "name_ko": "TSMC 월간 매출 (4월)",
        "name_en": "TSMC monthly revenue (April 2026)",
        "value": "NT$410.73B (US$12.6B), +17.5% YoY, -1.1% MoM",
        "ytd": "YTD Jan–Apr 2026 NT$1,544.83B (+29.9% YoY)",
        "q1": "Q1 2026: Revenue NT$1,134.1B (US$35.9B, +35.1% YoY); GM 66.2%; Net NT$572.5B (+58.3% YoY)",
        "source": "pr.tsmc.com (매월 10일)",
        "threshold": "월 YoY <+15% 2개월 연속 = 감속 / >+25% 지속 = 가속 — 현재 +17.5%는 이미 경고 밴드 내",
    },
    "SK_HYNIX": {
        "name_ko": "SK하이닉스 Q1 2026",
        "name_en": "SK Hynix Q1 2026",
        "value": "Revenue KRW 52.58T (US$35.55B), +198% YoY, +60% QoQ",
        "op_margin": "Operating profit KRW 37.61T, 영업이익률 72% (Nvidia/TSMC 최근 분기 초과, 사상 최고)",
        "quote": "CFO: 'Customer requests for HBM already exceed our planned production capacity for the next three years.'",
        "hbm": "HBM4 양산 시작, HBM4E 샘플 2H 2026, 양산 2027",
        "source": "skhynix.com IR + PRNewswire",
        "threshold": "HBM 코멘트가 'supply equals demand' 또는 'inventory build'로 전환 = 사이클 톱 1차 신호",
    },
    "SAMSUNG_DS": {
        "name_ko": "삼성전자 Q1 2026 (DS)",
        "name_en": "Samsung Memory (Device Solutions) Q1 2026",
        "value": "전사 매출 KRW 133.9T (~$90B), 영업이익 KRW 57.2T (~$41.6B, +756% YoY, FY2025 전체 KRW 43.6T 초과)",
        "ds": "DS 매출 KRW 81.7T, DS 영업이익 KRW 53.7T (Q1 2025 ~KRW 1T 대비), Memory KRW 74.8T",
        "quote": "메모리 임원: 'demand fulfillment rate is now at a record low... customers are bringing forward their demand for 2027.'",
        "capex": "2026 CapEx 가이드: 110조원 이상 (삼성 3월 19일)",
        "source": "news.samsung.com/global",
        "threshold": "DS 영업이익률 (~65%+) — QoQ >5pp 하락 = 메모리 변곡점",
    },
    "MICRON": {
        "name_ko": "마이크론",
        "name_en": "Micron",
        "value": "HBM 비중 + 포워드 가이드 추적",
        "source": "MU 10-Q (CIK 0000723125)",
        "threshold": "HBM 매출 QoQ 하향 가이드 = 광범위 감속 신호",
    },
    "NVDA_DC": {
        "name_ko": "엔비디아 데이터센터",
        "name_en": "Nvidia data center revenue",
        "value": "Q1 FY2027 (5/20/2026): 데이터센터 $75.2B",
        "breakdown": "하이퍼스케일러 $38B (>절반), 'ACIE' (AI clouds + 산업/엔터프라이즈) $37B; AI 클라우드 매출 YoY 3배+",
        "networking": "네트워킹 $14.8B ≈ DC의 19.7% (Converge Digest)",
        "transition": "Hopper→Blackwell 거의 완료, Blackwell ~70%",
        "source": "NVDA 10-Q (CIK 0001045810)",
        "threshold": "QoQ 순증 >+10% 가속 / <+5% 경고",
    },
    "ASML": {
        "name_ko": "ASML Q1 2026",
        "name_en": "ASML Q1 2026",
        "value": "Net sales €8.8B, GM 53.0%, Net €2.8B; 2026 가이드 €36–40B",
        "context": "Q4 2025 record €9.7B (High-NA 2대); 'customers are accelerating their capacity expansion plans for 2026 and beyond.'",
        "china_caveat": "2025 중국 매출 $11.06B (~29%); 2026 중국 'decline significantly' 가이드",
        "source": "asml.com + SEC 6-K",
        "threshold": "분기 시스템 수주 <€4B 2분기 연속 = 첨단 노드 팹 투자 롤오버",
    },
    "WFE": {
        "name_ko": "WFE (AMAT/LRCX/KLAC/TEL)",
        "name_en": "Wafer fab equipment",
        "value": "AMAT Q1 FY26 $7.01B (-2.1% YoY, 부진); LRCX $5.34B (+22.1%, 가이드 $5.70B); KLA Q3 FY26 (4/29) $3.415B (+11.5% YoY, 가이드 미드 상회)",
        "quote": "KLA CEO Rick Wallace: 'highly confident in our outlook for calendar year 2026.'",
        "wfe_2026": "컨센서스 ~$120B",
        "source": "SEC EDGAR",
        "threshold": "WFE 컨센 하향 = 가장 깨끗한 조기 감속 신호",
    },
}

GPU_HBM = {
    "GPU_LEAD_TIMES": {
        "name_ko": "GPU 리드타임",
        "name_en": "GPU lead times",
        "value": "H200 ~30주, B200/GB200 2026 완판",
        "source": "SemiAnalysis + 콜 멘션 ('compute-constrained' — Sundar Pichai, Colette Kress)",
    },
    "HBM_CONTRACT": {
        "name_ko": "HBM 컨트랙트 가격",
        "name_en": "HBM contract pricing",
        "value": "HBM4 Q2 2026 양산, HBM3E ASP 2026 소폭 상승 전망 (당초 하락 전망 반전)",
        "source": "trendforce.com/presscenter",
    },
    "DRAM_CONTRACT": {
        "name_ko": "DRAM 컨트랙트 가격",
        "name_en": "DRAM contract prices",
        "value": "Q1 2026 +90–95% QoQ (Server DRAM ~+90%, PC DRAM >+100% 모두 사상 최대); Q2 2026 +58–63% QoQ",
        "context": "AI가 2026 글로벌 DRAM 웨이퍼 capa의 ~20% 소비 전망",
        "source": "trendforce.com/presscenter/news/20260331-12995.html",
        "threshold": "QoQ <+10% 가격 둔화 2분기 지속 = 메모리 슈퍼사이클 종료",
    },
    "NAND": {
        "name_ko": "NAND 가격",
        "name_en": "NAND prices",
        "value": "Q1 2026 +55–60% QoQ, Q2 2026 +70–75% QoQ; 엔터프라이즈 SSD가 최대 세그먼트",
        "source": "TrendForce",
    },
}

STOCKS = {
    "SOX": {
        "name_ko": "PHLX Semiconductor Index (SOX)",
        "name_en": "PHLX Semiconductor Index",
        "value": "11,739.79 (5/20/2026, +3.84% on day, +4.49% post-Nvidia)",
        "range_52w": "52주 4,647.30–12,141.50",
        "source": "FRED NASDAQSOX / yfinance ^SOX",
        "threshold": "50d/200d 크로스 + SOX/SPX 상대 강도",
    },
    "SOXX_ETF": {
        "name_ko": "SOXX ETF",
        "name_en": "SOXX ETF",
        "value": "NAV $496.57 (5/19/2026), YTD +65.02%, AUM ~$34B",
        "source": "etf.com / yfinance",
    },
    "SINGLES": {
        "name_ko": "주요 종목",
        "name_en": "Key single names",
        "value": "NVDA 포워드 PER ~30–35× (40+ 피크 대비 디레이팅), TSMC ~22×",
        "source": "yfinance",
    },
    "ETF_FLOWS": {
        "name_ko": "ETF 플로우",
        "name_en": "ETF flows (SOXX/SMH)",
        "value": "4주 누적 모니터",
        "source": "etf.com",
        "threshold": "4주 순유출 >$2B = 센티 브레이크",
    },
}

POWER_INFRA = {
    "INTERCONNECT": {
        "name_ko": "美 인터커넥션 큐",
        "name_en": "US interconnection queue",
        "value": "2025말 2,060 GW 활성 (YoY -12%, 첫 감소 — LBNL 'thinning of the herd')",
        "context": "408 GW가 IA draft/실행 완료; 중위 IR→COD >4년 (2000–2007의 2배); 역사적 완공률 13–14%",
        "source": "emp.lbl.gov/queues (무료 Excel, May 2026 업데이트)",
    },
    "IEA": {
        "name_ko": "IEA 데이터센터 전력 전망",
        "name_en": "IEA data center electricity",
        "value": "485 TWh (2025) → ~950 TWh (2030); AI-focused DC 3배+",
        "context": "2025 글로벌 DC 전력 수요 +17%, AI-focused DC +50%",
        "quote": "IEA: 'capital expenditure [of the five largest tech companies] exceeded USD 400 billion in 2025 – and is expected to jump by another 75% in 2026.'",
        "source": "iea.org/reports/electricity-2026 (Apr 2026 업데이트)",
    },
    "PPA": {
        "name_ko": "천연가스/원전 PPA",
        "name_en": "Natural gas / nuclear PPAs",
        "value": "현재 월 ~2건 대형 거래 (MSFT-TMI, AMZN-Talen, GOOG-Kairos, META-Constellation)",
        "source": "Reuters/Bloomberg + Google News",
        "threshold": "월 <1건 = 전력 병목 내러티브 균열 또는 CapEx 회수",
    },
}

EFFICIENCY = {
    "FRONTIER_INTELLIGENCE": {
        "name_ko": "프론티어 모델 인텔리전스",
        "name_en": "Frontier intelligence index",
        "value": "GPT-5.5 (xhigh) 60점 (AA Intelligence Index v4.0 1위)",
        "context": "공동 2위 Claude Opus 4.7, Gemini 3.1 Pro Preview; 최저 비용 Qwen3.5 0.8B @ $0.01/M blended",
        "source": "artificialanalysis.ai",
        "threshold": "지능 ↑ & $/토큰 ↓ → 토큰 소비 ↑ (Jevons); DeepSeek-style 효율 이벤트 = 매출/토큰 압축 위험 — 2026 아직 발생 안 함",
    },
    "TOKEN_COST": {
        "name_ko": "토큰당 비용",
        "name_en": "Cost per token trends",
        "value": "Claude Sonnet 4.6 $3/$15, Opus 4.7 $5/$25, GPT-5.5 비슷",
        "source": "각사 가격",
        "threshold": "분기 -50% 가격 컷 & 볼륨 비례 미동반 = 매출/CapEx 디커플",
    },
    "OPEN_SOURCE": {
        "name_ko": "오픈 vs 폐쇄 갭",
        "name_en": "Open-source vs proprietary gap",
        "value": "Llama 4 Scout (10M context), Qwen 3.5, DeepSeek V3.2 — 프론티어 대비 ~5점차에 5–20× 저비용",
        "source": "Artificial Analysis",
        "threshold": "오픈소스가 AA 인덱스에서 프론티어 크로스 = 하이퍼스케일러 API 가격 주요 리스크",
    },
}

ENTERPRISE = {
    "RAMP": {
        "name_ko": "Ramp AI Index",
        "name_en": "Ramp AI Index",
        "value": "May 2026: Anthropic 34.4%, OpenAI 32.3%, 전체 50.6%",
        "source": "ramp.com/leading-indicators",
    },
    "AI_SAAS": {
        "name_ko": "AI SaaS (Salesforce, ServiceNow)",
        "name_en": "AI SaaS revenue",
        "value": "Salesforce Data Cloud + AI ARR >+90% YoY 공시",
        "source": "SEC EDGAR 10-Q 세그먼트 코멘트",
        "threshold": "<+50% 둔화 = 기업 소화 국면",
    },
    "MCKINSEY_STANFORD": {
        "name_ko": "McKinsey/Stanford AI Index",
        "name_en": "McKinsey State of AI / Stanford AI Index",
        "value": "지연성 — 새너티 체크 용도",
        "source": "mckinsey.com, aiindex.stanford.edu",
    },
}

MACRO_POLICY = {
    "EXPORT_CONTROL": {
        "name_ko": "美-中 칩 수출 통제",
        "name_en": "US–China chip export controls",
        "value": "BIS Jan 13–15, 2026 최종 규정 (FR 2026-00789): H200/MI325X 중국·마카오에 case-by-case 심사 + Section 232 25% 관세 (Trump 1/14 포고)",
        "context": "Blackwell (B200/GB200/GB300) 거부 추정 유지; AI OVERWATCH Act (H.R. 6875) 1/21 외교위 42-2 통과 — Blackwell 중국 2년 금수; Nvidia Q1 FY26 H20 재고 $4.5B 상각",
        "source": "bis.gov/news-updates, federalregister.gov",
    },
    "CHIPS_ACT": {
        "name_ko": "CHIPS Act 자금",
        "name_en": "CHIPS Act funding flows",
        "value": "Advanced Manufacturing Investment Credit 2026말 만료",
        "context": "SIA 주도 연합 5/12/2026 연장 촉구 서한",
        "source": "nist.gov/chips, commerce.gov",
        "threshold": "연장 = CapEx 바닥 / 만료 = 2027 美 팹 ~10% 역풍",
    },
    "FED": {
        "name_ko": "Fed 정책 / IG 스프레드",
        "name_en": "Fed policy / IG spreads",
        "value": "FRED: FEDFUNDS, BAMLC0A4CBBB (BBB), T10Y2Y",
        "source": "fred.stlouisfed.org",
        "threshold": "BBB >50bp 와이드닝 또는 10s2s 재-인버전 = 하이퍼스케일러 채권 파이프라인 자금 충격",
    },
}

DIAGNOSIS = {
    "verdict": "ACCELERATING — 단, 자금조달 모델에 첫 균열",
    "summary": (
        "Q1 2026는 테크 역사상 가장 큰 단일 분기 CapEx 상향 수정. "
        "Anthropic $9B→$44B (5개월), OpenAI $20B→$24B (4개월), "
        "MSFT AI 런레이트 $37B (+123%), GCP +63%, AWS +28% (15분기 최고). "
        "공급망 가속: SIA +79.2% YoY, TSMC YTD +29.9%, SK하이닉스 영업이익률 72%, "
        "삼성 DS 이익 ~50× YoY, DRAM 컨트랙트 가격 Q2 +58–63% QoQ."
    ),
    "cracks": [
        "자금원 전환: 현금→채권 (Big 5 2025년 $121B 발행, 2020–2024 평균 $28B 대비 4×+; Alphabet Q1 2026 $31.1B 신규)",
        "시장 첫 푸시백: META 가이드 상향 직후 ~6% 하락, MSFT/AMZN도 약세",
        "전력·패키징 병목 구조화: SK Chey '2030년까지 부족 — 웨이퍼 >20% 부족 예상', 인터커넥션 큐 IR→COD >4년, 역사적 완공률 14%",
        "지정학 와일드카드: H200/MI325X 케이스-바이-케이스, AI OVERWATCH 법안 — Nvidia/AMD에 분기 $5–15B 매출 불확실성",
    ],
    "posture": [
        "SOX 12,000 위에서는 반도체 익스포저 일부 트리밍 (현재 11,740, 52주 고점 12,141 대비 3% 이내)",
        "메모리 (SK하이닉스, 삼성, 마이크론) 비중확대 유지 — DRAM 컨트랙트 가격 QoQ <+20% 둔화 전까지",
        "다음 두 번의 TSMC 월간 (6/10, 7/10) 주시: YoY <+15% 2개월 연속 = 첫 하드 감속 (현재 +17.5%로 이미 경고 밴드 내)",
        "FRED BAMLC0A4CBBB와 다음 ORCL/META 본드 주시 — 동급 IG 대비 >150bp 와이드 = 자금조달 제약",
        "단일 하이퍼스케일러 CapEx 컷 (단순 둔화 아닌) = 레짐 시프트",
    ],
}
