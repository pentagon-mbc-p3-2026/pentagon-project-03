# TEAM PENTAGON

**MBC AI Data Journalism Project 03 · Steam Data Analytics & Interactive News Platform**

> **게임은 많아졌는데, 우리의 선택권도 넓어졌을까?**  
> Steam 데이터로 살펴보는 게임 시장 변화와 한국 소비자의 선택 환경.

| 프로젝트 기간 | 내부 시연판 | 공개 저장소 | 운영 배포 |
| --- | --- | --- | --- |
| 2026.12.14–12.29 (KST) · 72시간 | RESET FIX1 · 내부 발표용 APPROVED | PUBLIC · PR #6/#8/#9/#10/#11 MERGED · Main Source Integration COMPLETE | HOLD |

> **v0.2 REVIEW · 2026-12-24 KST**  
> Internal Presentation Edition은 김형석 승인 범위의 내부 발표용 APPROVED이며 RESET FIX1 기술 동결 상태입니다. 공개 GitHub 저장소의 코드 통합과 공개 실행판은 별개입니다. PR #6·#8·#9는 develop에 병합됐습니다. PR #10·#11도 MERGED이며 Main Source Integration은 COMPLETE입니다. DEV-12 Scoped Technical Integration QA는 PASS, Overall Integration Readiness 및 R6 Overall QA는 PARTIAL입니다. main 소스 통합은 공개 실행판·실데이터·운영 배포 승인을 의미하지 않습니다.

## 01. Project Overview — 프로젝트 소개

TEAM PENTAGON은 Steam 게임 시장의 공급 변화가 한국 소비자의 실제 선택 환경과 어떤 관계를 갖는지 탐구하는 공익적 인터랙티브 데이터 저널리즘 프로젝트입니다.

공급 다양성, 가격 접근성, 한국어 지원, 이용자 평가를 함께 살펴보고 검증된 데이터를 시각화·기사·AI 뉴스 영상·뉴스저널로 연결합니다. 게임 추천이나 순위 제공이 목적이 아니며, 연구 결론을 미리 정하지 않습니다.

## 02. Research Questions — 연구 질문

| 관점 | 질문 |
| --- | --- |
| Supply | 게임 출시 후보와 장르 구성은 어떻게 변화했는가? |
| Price | 한국 지역 원화 가격과 추가 비용은 선택에 어떤 영향을 주는가? |
| Language | 한국어 메뉴·자막·음성 지원은 선택 환경과 어떤 관계가 있는가? |
| Reviews | 동일한 관측 조건에서 이용자 평가에는 어떤 차이가 나타나는가? |
| Choice | 여러 조건을 동시에 적용하면 선택 범위는 어떻게 달라지는가? |

- 분석 기간: 2017–2026년. 2026년은 부분 연도이며 출시 기준일과 관측일은 구분합니다.
- 모집단: 고유 AppID를 기준으로 자격을 검수한 정식 출시 유·무료 본편. DLC, 체험판, 테스트, 합본, 앞서 해보기 등은 별도로 분류합니다.
- 목표 산출물: 유효 데이터 10,000행 이상, 서로 다른 차트 8종 이상, 인터랙티브 웹, 기사·AI 뉴스 영상·뉴스저널. 실데이터의 최종 적격 수와 요건 충족 여부는 아직 확정되지 않았습니다.
- 연구 결과는 승인된 실제 데이터와 담당자의 검증 근거에 따라 작성합니다. 합성 결과를 실제 시장의 분석 결과로 인용하지 않습니다.

## 03. Team & Responsibilities — 팀 구성

| 이름 | 역할 | 담당 업무 |
| --- | --- | --- |
| 박찬흠 | Team Leader / Data | 팀 운영, 데이터 수집·정제·검증, 공통 데이터셋 및 데이터 사전, 기사·저널, 발표자료 취합 |
| 김태윤 | Analytics | 통계 분석, Power BI, 시각화 및 수치 검증, 웹 시각화 교차 확인 |
| 김형석 | Development | 시스템 설계, UI/UX, Frontend, Backend, 통합, GitHub 및 개발 QA |
| 정세윤 · 이진욱 | News Content | AI 뉴스 영상 및 뉴스 콘텐츠 공동 제작·검수 |
| 팀원 전원 | All Members | 분야 간 교차 검수, 실제 사용자 확인, 발표 |

프로젝트 팀은 5명이며 강사는 교육·검수 역할을 수행합니다. ChatGPT(CT)와 Codex는 개발·검토·문서화·검증 지원에 활용했습니다. 연구 판단, 팀원 기여, 사용 권리, 승인 및 최종 검수는 사람이 책임집니다. 이름과 담당 업무는 MBC AI 데이터 저널리즘 수업 프로젝트의 기여 내역을 보여줍니다.

## 04. User Experience — R6 인터랙티브 웹

INTRO에서 연구 질문을 소개하고 MAIN CITY를 중심으로 여섯 개의 콘텐츠 공간(WORLD)을 탐색합니다. 내부 R6 시연판은 도시 간판을 선택하면 카메라가 해당 간판으로 이동하고 액체막 너머 세계로 진입하는 동선으로 설계했습니다. 복귀·조건 공유·상세 보기 등을 연결해 인터랙티브 뉴스의 흐름을 구성합니다.

| WORLD | Visual theme | 기능 | 내부 시연판 및 콘텐츠 상태 |
| --- | --- | --- | --- |
| DATA WORLD | LOST KINGDOM | 분석 차트 8개, 지표 탐색, 상세 보기 | 합성 v2 차트 경로 독립 검증 |
| CHOICE WORLD | PIXEL PLANET | 예산·한국어 메뉴 조건, 선택 범위 탐색 | C08 양방향 조건 공유, RESET FIX1 집중 재시험 PASS |
| NEWS STUDIO | THE WASTELAND | 뉴스 콘텐츠와 분석 맥락 탐색 | 공간 진입·복귀 확인; 최신 승인 기사 인계 대기 |
| NEWS CINEMA | DREAM WORLD | 뉴스 영상 공간, 안내·재생 UI | CIN-ESC-01 종결; 실제 최종 MP4·오디오 검증 별도 |
| JOURNAL ARCHIVE | TOY UNIVERSE | 기사 및 뉴스저널 열람 공간 | 내부 화면 접근 확인; 최종 콘텐츠 및 PDF 이용 검증 대기 |
| DATA LAB | DATA MATRIX | 데이터 기준·방법·검증 정보 | 합성 v2 Snapshot 연결 표시 확인 |

위 기능은 내부 합성 실행판을 설명합니다. 이미지·데이터가 내장된 R6 전체 HTML과 콘텐츠는 공개 승인 범위 밖이며 Public Edition 실행판은 BLOCKED입니다.

### Website Showcase — 내부 시연 화면

아래 화면은 2026-12-24에 인계된 내부 시연 자료입니다. 합성 검증용 데이터 및 시연 콘텐츠를 포함하며 실제 시장 분석 결과, 공개 실행판 또는 운영 배포를 의미하지 않습니다. GitHub의 승인 개발 기반과 시연 화면은 별개입니다.

#### MATRIX INTRO

![MATRIX INTRO](docs/assets/screenshots/01-matrix-intro.webp)

프로젝트의 핵심 연구 질문을 제시하고 ENTER를 통해 도시 탐색을 시작하는 도입 화면.

#### MAIN CITY — CYBERPUNK CITY

![MAIN CITY — CYBERPUNK CITY](docs/assets/screenshots/02-main-city.webp)

도시의 여섯 개 콘텐츠 간판을 통해 데이터, 뉴스, 아카이브, 분석 공간으로 이동하는 탐색 허브.

#### Website Demo — 웹사이트 시연 영상

[![웹사이트 시연 영상 썸네일 — MAIN CITY](docs/assets/screenshots/02-main-city.webp)](docs/assets/demo/pentagon-demo-480p.mp4?raw=true)

[▶ 웹사이트 시연 영상 보기 · 2분 46초 · 480p · 20.7 MB](docs/assets/demo/pentagon-demo-480p.mp4?raw=true)

<!-- 승인된 공개 시연 영상 URL 확보 후 MAIN CITY 썸네일을 영상 링크로 연결. 원본 영상은 repository에 포함하지 않음. -->

#### CITIZEN VOICES

![CITIZEN VOICES](docs/assets/screenshots/03-citizen-voices.webp)

시민 관점의 질문을 탐색하고 관련 데이터 콘텐츠로 연결되는 인터랙션.

#### DATA WORLD

![DATA WORLD](docs/assets/screenshots/04-data-world.webp)

연도별 출시 후보와 여러 연구 지표를 인터랙티브 차트로 탐색하는 화면. 표시 수치는 합성 검증용 예시.

#### CHOICE WORLD

![CHOICE WORLD](docs/assets/screenshots/05-choice-world.webp)

가격·언어 지원 등 조건에 따라 선택 범위가 어떻게 달라지는지 탐색하는 화면. 표시 수치는 합성 검증용 예시.

#### NEWS STUDIO

![NEWS STUDIO](docs/assets/screenshots/06-news-studio.webp)

가격 및 한국어 지원 관점의 뉴스 기사로 접근하는 공간.

#### NEWS CINEMA

![NEWS CINEMA](docs/assets/screenshots/07-news-cinema.webp)

뉴스 영상, 자막, 대본, AI 제작 정보에 접근하는 영상 시연 공간.

#### JOURNAL ARCHIVE

![JOURNAL ARCHIVE](docs/assets/screenshots/08-journal-archive.webp)

뉴스저널 열람과 관련 자료 안내를 위한 아카이브 시연 공간.

#### DATA LAB

![DATA LAB](docs/assets/screenshots/09-data-lab.webp)

출처, 분석 방법, 데이터 구조, 검증, 한계, 제작진 정보를 안내하는 공간.

### Data Visualization — C01~C08

| ID | 분석 주제 | Schema v2 집계 배열 |
| --- | --- | --- |
| C01 | 출시 후보 | `release_candidates` |
| C02 | 연도별 장르 비중 | `genre_share_by_year` |
| C03 | 유료 게임 가격 분포 | `price_distribution` |
| C04 | 본편 및 선택 DLC 비용 | `dlc_cost_comparison` |
| C05 | 한국어 메뉴·자막·음성 지원 | `korean_support_by_feature` |
| C06 | 출시연도별 한국어 지원율 | `korean_support_by_year` |
| C07 | 리뷰 수와 긍정률 | `review_comparison` |
| C08 | 조건별 소비자 선택권 | `choice_funnel`, `choice_filter_combinations` |

분석 주제 8개와 집계 배열 9개는 별개의 수입니다. 내부 v2 합성 Snapshot의 76행은 차트 및 보조 집계 행의 합이며, 게임 수 또는 실제 적격 표본 수가 아닙니다. 합성 선택 모델은 12개 테스트 항목을 사용합니다.

## 05. System Architecture — Static-first Hybrid

조회 중심 서비스에서는 사전 생성·검증된 정적 데이터 전달을 우선합니다. Backend Foundation은 데이터 검증과 Snapshot 생성에 집중하고 FastAPI의 상태 확인 기능을 유지합니다. 내부 웹 시연판에 운영 API 서버나 관계형 DB는 필수 의존성이 아닙니다.

### Architecture: 구현·검증 경로와 후속 승인 경로

```mermaid
flowchart TD
    subgraph Internal["내부 합성 구현 및 검증"]
        S["합성 입력 - 별도 관리"] --> V["Python Backend<br/>로딩 / Schema 검증"]
        V --> M["Manifest v1 + Snapshot<br/>Schema v1 또는 v2"]
        M --> A["Frontend Adapter<br/>버전 / SHA-256 / 형식 검증"]
        A --> W["R6 내부 시연판<br/>C01-C08 / Choice / Worlds"]
        H["FastAPI GET /health<br/>독립 상태 확인"]
    end
    subgraph Review["실데이터 및 편집 검수 - 별도 승인"]
        R["Steam 자료<br/>출처 / 이용권 / 자격 검수"] -.-> C["CLEAN / ANALYSIS<br/>공통 집계 기준"]
        C -.-> B["Power BI"]
        C -.-> N["기사 / 영상 / 저널"]
        B -.-> P["수치 일치 / 사람 검수 / 공개 승인"]
        N -.-> P
        P -.-> M
    end
    W -.-> Q["공개 적격 소스 선별 및 PR 검수"]
    Q -.-> E["Public Edition<br/>BLOCKED"]
    E -.-> D["운영 배포<br/>HOLD"]
```

실선은 합성 개발 및 검증 범위를, 점선은 목표 연결 또는 승인 필요 경로를 나타냅니다. `/health`는 별도의 상태 확인이며, 실데이터 제공 API나 운영 시스템의 동작을 증명하지 않습니다.

### Backend Foundation & data connection

- Python 기반 데이터 로딩, Schema 검사, Snapshot 생성, Manifest·해시 무결성 검증.
- FastAPI의 `GET /health`는 HTTP 응답 가능 여부만 확인합니다. `/docs`는 Swagger UI, `/openapi.json`은 OpenAPI 정의입니다.
- 기존 G3 합성 v1/v2 제공 경로를 보호합니다. R6에서 v1 전용 loader가 v2 Manifest를 거부한 ALIGN-01 연결 문제는 기존 v2 Adapter를 재사용하여 수정했습니다.
- 내부 R6는 `loadHandoff(signal)` → `loadSnapshot(2, trust, signal)`로 신뢰값과 원본 바이트를 확인하고 하나의 검증된 v2 모델을 차트와 선택 탐색에 사용합니다. v1은 별도 기준으로 보존하며 검증 실패 시 자동 대체하거나 이전 값을 정상 결과처럼 표시하지 않습니다.
- RESET FIX1은 공유 초기화 상태만 수정하고 CSP(Content Security Policy) 스크립트 해시를 갱신했습니다. 첫 진입 상태는 기존과 동일하고, Reset은 예산·한국어 메뉴 모두 OFF로 돌아갑니다. Backend, 계약, 데이터 및 디자인은 변경하지 않았습니다.

## 06. Technology Stack — 실제 사용 기술과 개발 환경

| 영역 | 기술 및 버전 | 근거 범위 |
| --- | --- | --- |
| OS / 개발 환경 | Windows 11, PowerShell, VS Code | 기존 로컬 개발·독립 QA 환경 |
| Frontend | HTML5, CSS, Vanilla JavaScript, Canvas/SVG 및 로컬 차트 렌더링 | R6 내부 시연 및 로컬 FE 기반 |
| JavaScript 실행 환경 | Node.js 24.21.0 | 12/23 개발 환경 및 ALIGN-01 QA 기록 |
| Backend | Python 3.12.10 | 기존 Backend 가상환경 기록 |
| Backend 고정 의존성 | FastAPI 0.168.1, Pydantic 2.14.4, Uvicorn 0.57.0 | 기존 `requirements.txt` Pin; 최종 공개본 별도 설치 검증 필요 |
| 데이터 | CSV, JSON, SHA-256, Web Crypto | 데이터 전달 계약과 검증 |
| Analytics | Power BI Desktop | 내부 분석 및 합성 시연 기반; 최종 버전·실데이터 동등성 미확정 |
| QA | pytest 9.2.0, Playwright Core, Chrome 159.0.8154.112 | 기존 개발 요구사항 및 12/23 독립 QA 환경 |
| 협업 | Git 2.55.0.windows.5, GitHub | 기존 Windows 개발 환경 |
| DB / 운영 인프라 | 관계형 서비스 DB 미구축, 정적 호스팅 우선 검토 | 운영 DB·배포 미승인 |

버전은 프로젝트 개발 기록에 근거하며 최신 배포 버전 또는 모든 팀원의 설치 환경을 의미하지 않습니다. React, 운영 PostgreSQL, AI Agent, 운영 데이터 API, 실제 클라우드 배포를 구현 완료 기술로 표시하지 않습니다.

## 07. Data Contract & Pipeline — 데이터 연결 규격

Data Contract v0.4는 팀 승인된 전달 기준입니다. v0.25 데이터 인계는 내부 개발 호환성 범위에서 수용됐으며 기사·저널 등 후속 변경분은 담당자의 승인 가능한 최신본을 별도로 인수합니다.

| 관리 층위 | 적용 기준 | 역할 |
| --- | --- | --- |
| Data Contract | v0.4 | 공통 데이터, 집계·단위·정의 및 제공 조건 |
| 공통 데이터 구조 | 32열 | 원천 상세 필드 이름·순서·자료형 기준; 모든 집계 행에 32열을 강제하지 않음 |
| Payload Schema | v1 / v2 | 각 버전의 JSON 구조; v2는 C01~C08 및 보조 배열 규격 |
| Manifest | v1 | Snapshot 버전·참조·SHA-256 및 승인 범위 |
| Publication | `synthetic_dev` / `publication_approved=false` | 내부 개발 프로필; 실제 제공 및 재배포 승인과 별개 |

```mermaid
flowchart LR
    R["RAW<br/>출처 / 원천 / 이용권"] --> C["CLEAN<br/>자격 / 정제 / AppID"]
    C --> A["ANALYSIS<br/>단위 / 분모 / 공통 집계"]
    A --> V{"Schema / 값 / 무결성"}
    V -->|통과| S["SERVING<br/>Manifest + JSON"]
    V -->|실패| X["표시 차단 / 오류 기록"]
    S --> Q["BI / 웹 / 콘텐츠 교차 검수"]
    Q --> P{"사람 및 공개 승인"}
    P -->|미승인| I["내부 검수만"]
    P -->|승인| E["Release 검토"]
```

이 데이터 파이프라인은 관리 원칙을 나타냅니다. 실제 RAW에서 공개 웹으로 이어지는 운영 경로의 완료를 의미하지 않습니다.

- AppID와 상품 ID는 전달 JSON에서 숫자가 아닌 문자열로 유지합니다. 미확인 CSV 값은 빈칸, JSON은 허용된 위치에서 null로 바꿉니다.
- 후보와 적격 본편, 무료와 0원, 가격과 미확인, 한국어 지원과 미확인은 서로 다른 상태입니다.
- 가격은 확인된 KR/KRW 기준으로 비교하고 정가·관측가·추가비용·구독 주기를 분리합니다.
- 리뷰 긍정률은 0~1 (화면 %), 0 분모는 미산출입니다. 관측 조건과 동일 분모를 유지합니다.
- 장르 복수 분류의 가중 집계, 관측일·버전·출처·이용권 기준을 유지합니다.
- 합성 데이터와 실데이터를 분리합니다. 계약 일치 또는 데이터 형식 PASS가 실제 데이터 자격 및 재배포 허가를 뜻하지 않습니다.

### Logical Data Model

| 데이터 단위 | 연결 기준 | 목적 |
| --- | --- | --- |
| Game / candidate | app_id | 게임 식별 및 본편 자격 |
| Release / genre | app_id, 출시연도·분류 기준 | 출시 후보 및 장르 집계 |
| Price / language / reviews | app_id, 관측일 및 조건 | 경제·언어 접근성 및 평가 |
| Chart / choice | 지표 ID, 기간, 분모, 조건 및 버전 | BI·웹 교차 검수 |
| Manifest / snapshot | 버전 및 payload SHA-256 | 제공 범위, 무결성 |

파일 기반 논리 구조이며 실제 관계형 서비스 DB의 ERD는 아닙니다.

## 08. Repository Structure — 공개 저장소 구조

[GitHub Repository](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03) · [Organization](https://github.com/pentagon-mbc-p3-2026)

### A. 원격 main/develop 기준선 (2026-12-24 조회)

```text
pentagon-project-03/
├── .github/
│   ├── pull_request_template.md
│   └── workflows/                    # 자리표시자
├── analysis/                         # 자리표시자
├── backend/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── main.py
│   ├── requirements-dev.txt
│   ├── requirements.txt
│   ├── schema_v2.py
│   └── schema_validator.py
├── content/                          # 자리표시자
├── database/                         # 자리표시자
├── frontend/
│   ├── compat/
│   │   ├── handoff.js
│   │   ├── snapshot.js
│   │   └── synthetic-v2.js
│   └── js/
│       ├── data-loader.js
│       └── world-model.js
├── docs/
│   ├── DATA_QUALITY.md
│   ├── FACT_CHECK.md
│   ├── QA_GUIDE.md
│   └── QA_REPORT.md
├── scripts/
│   ├── check_start.py
│   ├── fact_check.py
│   └── validate_data.py
├── tests/
│   ├── test_data_quality.py
│   └── test_health.py
├── .env.example
├── .gitattributes
├── .gitignore
├── AGENTS.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── README.md
└── SECURITY.md
```

주요 경로만 표시했으며 일부 .gitkeep은 생략했습니다. 2026-12-24 승인 기준 main은 `2c770020b42f07c603e9ed98f7c6340e183c7262`, develop은 `022e7ceff841f6c1b6217a960cde8b40022673d3`입니다. 두 Branch의 공통 Tree는 `258c4f96416f1f5ddd41205bc41bfb42e2a7e7d0`이며 등록 파일 39개, 승인 기술 소스 무결성 13/13(Backend 8개·Frontend 5개)입니다. PR #10 문서 통합 및 PR #11 main 소스 통합은 MERGED / Main Source Integration COMPLETE입니다. 12/23의 develop 선행 Commit 수와 통합 대기 상태는 당시 기준의 역사 기록입니다.

### B. 공개 코드 통합 범위 — Feature Branch 등록·develop 및 main 소스 통합 완료

| 구분 | 등록 검수 범위 | 실행 제한 |
| --- | --- | --- |
| Governance | Root README, CHANGELOG, 공개 운영 정책 및 기존 관리 문서의 승인 변경분 | 공통 파일 변경은 GitHub 담당자 조율 |
| Backend | 최종 8개: Health Foundation, 데이터 loader·Schema 검증 소스, Health 시험 및 의존성 명세 | Snapshot 생성·내부 데이터 시험은 제외 |
| Frontend | 최종 5개: v2 Adapter 및 공유 데이터 로더·모델 | 화면, 이미지, 데이터가 포함된 완전한 R6 앱 아님 |
| RESET FIX1 | 종결·재현 관계 및 공개 제한에 관한 문서 기록 | HTML·ZIP·Fixture·미디어·build.py·patch.py는 최종 소스 Allowlist 밖 |

최종 승인 등록 범위는 아래 Backend 8개와 Frontend 5개입니다. Backend `feat/backend-foundation` (`440a1bd5d75b1cf2cb0b5d0c88aa06ab1e6f9126`) 및 Frontend `feat/web-foundation` (`01f5bb1668a747339733748cc55ddea0424ecbae`)의 Commit·Push는 COMPLETE입니다. [PR #8](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/8)과 [PR #9](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/9)는 독립 리뷰 승인 및 동기화 후 MERGED입니다. [PR #6](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/6)도 MERGED이며 아래 목록은 승인 develop 기준에 실제 통합된 소스 범위입니다. 위 SHA는 최초 소스 등록 Commit의 역사적 식별값입니다. DEV-12 Scoped Technical Integration QA PASS와 Overall Integration Readiness PARTIAL을 구분합니다. [PR #10](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/10) 및 [PR #11](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/11)은 MERGED이며 main 소스 통합은 COMPLETE입니다.

| Backend 최종 8개 | 역할 |
| --- | --- |
| backend/__init__.py | Backend 패키지 |
| backend/data_loader.py | 데이터 bytes·JSON·무결성 검증 |
| backend/main.py | Health API |
| backend/requirements-dev.txt | Health 테스트를 포함한 개발 의존성 명세 |
| backend/requirements.txt | 실행 의존성 명세 |
| backend/schema_v2.py | 합성 v2 Schema 검증 |
| backend/schema_validator.py | v1·공통 검증 규칙 |
| tests/test_health.py | Health·OpenAPI 테스트 |

| Frontend 최종 5개 | 역할 |
| --- | --- |
| frontend/compat/handoff.js | 고정 trust 전달 |
| frontend/compat/snapshot.js | Snapshot 로드·버전 분기 |
| frontend/compat/synthetic-v2.js | 합성 v2 검증·매핑 |
| frontend/js/data-loader.js | 공통 데이터 loader |
| frontend/js/world-model.js | 공통 모델·조건 계산 |

Backend에서 B01/B02의 별도 CHANGELOG, B04 analytics_inspection.py, B11 snapshot.py, B12 synthetic_v2.py, B13 test_data_serving.py, B14 test_data_serving_v2.py는 이번 등록 대상에서 제외하고 기존 내부 파일을 보존합니다. 공개 범위에는 Snapshot 생성기와 내부 데이터 테스트 전체가 포함되지 않습니다. 각 소스 Commit에는 해당 Branch의 Root CHANGELOG 기록이 필요하며, 문서 Branch의 기록만으로 대신하지 않습니다.

R6 재빌드는 기존 build.py로 frozen ALIGN 입력을 생성한 뒤 RESET FIX1 patch.py를 별도 출력 위치에서 적용해야 합니다. build.py 단독 실행은 이전 Reset 동작을 생성합니다. 기존 도구·입력·HTML은 내부 재현 경로이며 이번 최종 8개/5개 등록 범위에 포함되지 않습니다.

공개본에는 미승인 이미지, 원시·실데이터, 합성 Fixture, 내부 QA ZIP, 생성된 R6 HTML, 승인되지 않은 뉴스 콘텐츠를 포함하지 않습니다. 파일 단위 공개 적격성 및 의존성 검토 결과에 따라 전체 실행판은 BLOCKED로 유지합니다.

## 09. Getting Started — 설치 및 실행

### 팀 공동 실행 방법 · Python 3.12

**기본 실행판은 KINGDOM CHARTS 2와 CHOICE DIMENSIONS를 포함합니다.** Windows에서 루트의 `START.cmd`를 열거나 저장소 루트에서 `python run.py`를 실행합니다. ENTER → DATA WORLD에서 야간 왕국과 C01 촛불을 확인하세요. 종료는 Ctrl+C입니다.

- CHOICE WORLD에서 선택 가능(물), 확정 제외(용암), 미확인(자수정 동굴) 섬을 누르면 분류 근거가 열립니다. Esc로 돌아갑니다. WebGL을 사용할 수 없으면 큐브와 한 줄 설명이 표시됩니다. [Three.js r160 라이선스](frontend/THREE-LICENSE.txt)
- 기본 화면은 `frontend/kingdom-charts-2.html`입니다. Backend는 검토한 통합 HTML의 SHA-256도 검사합니다. 화면을 수정하면 인라인 CSP와 `backend/kingdom.py`의 PAGE_SHA256을 함께 검토하세요. 서버 시작 시 `backend/kingdom.py`가 내장 Manifest와 차트 데이터를 Backend의 합성 v2 생성 결과와 대조합니다. 화면은 검증된 내장 데이터를 사용합니다. FastAPI와 DB는 필요하지 않습니다.
- 기존 모듈형 G3는 `python run.py --g3`로 실행합니다. G3 모듈 수정은 독립 HTML에 자동 반영되지 않습니다.
- 기존 발표용 RESET FIX1은 `python runtime/r6-reset-fix1/run.py`로 실행하며 Enter로 종료합니다.

기본판과 G3는 터미널에 출력된 127.0.0.1 주소(8080 또는 8081)를 사용합니다. 두 포트가 모두 사용 중이면 이전 시연 서버 하나를 직접 종료하세요. 자동으로 브라우저를 열지 않으려면 `--no-browser`를 추가하세요. 합성 수치는 실제 시장 분석에 사용할 수 없습니다.

팀원은 최신 develop에서 업무별 브랜치를 만들고 CHANGELOG에 변경 사항을 기록한다. develop 대상 PR과 동료 검수 후 main 통합은 별도 승인한다.

### A. 공개 저장소 조회

Git이 설치된 환경에서 개인의 승인된 프로젝트 작업 디렉터리를 사용합니다. 이미 Clone한 저장소에서는 새 Clone을 반복하거나 기존 작업을 덮어쓰지 않습니다.

```bash
git clone https://github.com/pentagon-mbc-p3-2026/pentagon-project-03.git
cd pentagon-project-03
git branch -a
git status --short --branch
```

기본 Clone의 main에서 관리 문서·데이터 품질 보조 도구·Backend Health 및 Schema 검증 소스·Frontend 호환 모듈을 확인할 수 있습니다. 승인 main/develop은 같은 Tree이며 이 개발 기반은 완전한 내부 R6 실행판이 아닙니다. 내부 실행판의 HTML·Fixture·미디어·실행기·재현 도구는 공개 등록 범위 밖입니다. Clone만으로 전체 R6나 내부 Backend 데이터 테스트를 실행할 수 있다는 의미가 아니며, 의존성 설치 및 신규 환경 실행 검증은 별도입니다.

### B. 승인된 내부 합성 웹 시연판 (Windows / Offline)

내부 권한이 있는 팀원의 별도 전달 패키지용입니다. 공개 다운로드 또는 공개 배포 링크는 제공하지 않습니다.

- 기준: ALIGN-01-RESET-01 FIX1 동결본.
- 패키지는 승인된 별도 폴더에 전체 해제합니다. 실행기와 HTML을 같은 디렉터리에 유지합니다.
- Python 3 및 Chromium 계열 브라우저가 필요합니다. 실행기는 Python 표준 라이브러리의 로컬 HTTP 서버를 사용하며 인터넷 또는 API Key가 필요하지 않습니다.
- 아래 중 하나를 실행합니다.

```powershell
.\START.cmd
# 또는
python run.py
```

기본 주소 `http://127.0.0.1:8080/`, 포트 점유 시 `http://127.0.0.1:8081/`입니다. 터미널의 실행 URL을 확인하고 시연 중에는 서버를 유지합니다. 종료는 터미널에서 Enter입니다. HTML 직접 열기는 v2 데이터 로딩 보안 조건과 맞지 않을 수 있습니다.

- 복구: 기존 서버를 정상 종료 → 동일 실행기 재시작 → 승인된 동일 ZIP을 새 디렉터리에 재해제. 이전 Reset 결함이 있는 버전으로 최신 데이터 동작을 대체하지 않습니다.
- 동결 HTML SHA-256: `f7071532f6c9526f2717dc13395e5444c61a49bde3cf8fe43433b71be26d363e`. 이 식별자는 내부 시연판 기준이며 공개 소스 Commit SHA가 아닙니다.
- Windows START.cmd 정상 실행·종료는 수정 전 기준에서 독립 확인됐으며 FIX1 실행기 바이트는 동일합니다. FIX1에서 START.cmd 자체를 새로 재시험한 기록은 아닙니다.

### C. Backend Health Foundation (조건부)

기존 검증 환경은 Python 3.12.10 및 Windows 가상환경입니다. `backend/__init__.py`, `backend/main.py`, `backend/requirements.txt` 등 Health 최소 구성은 승인 develop에 통합됐습니다. DEV-12 Backend Health 4/4 PASS는 전달된 검증 범위이며, 신규 환경 설치 재현 완료를 뜻하지 않습니다. 아래 절차에는 승인된 설치 환경이 필요합니다. 이 절차를 현재 원격 Clone의 실행 보장으로 읽지 마십시오.

승인된 파일이 실제로 확보된 신규 Windows 환경에서의 설치 방법:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
```

이미 승인된 가상환경이 있다면 재구성하지 않습니다. 기존 로컬 검증 실행 방법:

```powershell
.\.venv\Scripts\python.exe -B -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

별도 터미널:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

기대 결과 HTTP 200, `{"status":"ok"}`. 종료 Ctrl+C. Swagger UI `http://127.0.0.1:8000/docs`는 기본 CDN 리소스로 인터넷 접근이 필요할 수 있습니다. `/openapi.json`은 API 명세 확인용입니다. 상태 API는 데이터 검증·배포 완료를 의미하지 않습니다.

### D. 시험 재현 — 공개 Health 범위와 내부 검증 분리

**공개 등록 범위의 Health 테스트:** 최종 Backend 8개에는 tests/test_health.py와 두 requirements 파일이 포함됩니다. 승인 develop에 해당 파일이 통합됐으며, 실제 파일과 승인된 설치 환경을 확보한 후에만 다음 절차를 사용합니다. 현재 원격 Clone의 실행 보장을 뜻하지 않습니다.

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend/requirements-dev.txt
.\.venv\Scripts\python.exe -B -m pytest -p no:cacheprovider tests/test_health.py -q
```

Health 실행에는 backend/__init__.py, backend/main.py, backend/requirements.txt가 필요하고, Health 테스트에는 pytest와 FastAPI TestClient의 httpx 등 개발 의존성이 추가로 필요합니다. /health, 읽기 전용 메서드, Swagger HTML 및 OpenAPI 계약을 확인하는 범위이며 데이터 제공·R6 통합 검증은 아닙니다.

**내부 Backend 데이터 검증 테스트:** tests/test_data_serving.py(B13), tests/test_data_serving_v2.py(B14)는 공개 등록 대상이 아닙니다. B13은 제외된 analytics_inspection.py·snapshot.py, B14는 제외된 snapshot.py·synthetic_v2.py 등에 의존하므로 최종 8개 묶음으로 실행할 수 없습니다. 해당 내부 시험은 별도 승인된 기존 환경·입력·전체 의존성에서만 관리합니다. 공개 저장소용 전체 pytest 명령으로 안내하지 않습니다.

**역사적 시험 결과:** 10절의 218 PASS, 29/29 PASS 등은 당시 내부 전체 환경의 기록이며 최종 공개 8개 묶음의 재시험 결과가 아닙니다. FE/RESET 집중 재시험도 해당 내부 패키지와 기존 Playwright/Chrome 환경의 기록입니다. 이번 README 통합에서 설치·서버·pytest·브라우저 시험은 실행하지 않았습니다.

## 10. Testing & Validation — 시험 결과와 범위

| 구분 | 날짜 | 검증 결과 | 범위 및 한계 |
| --- | --- | --- | --- |
| Backend DEV-08-04-R1 | 12/21 | 218 PASS (107+111) | 기존 합성 v1/v2 Backend 기술 검증, 경고 1건 |
| G3 Frontend 독립 R2 | 12/21 | Chrome v1 165/165, v2 165/165, Node 24/24 PASS | 기존 G3 Preview 기준; 직접 조작 120/120은 독립 자동화 기록이며 수동 UAT 아님 |
| Backend 계약 호환성 | 12/23 | 29/29 PASS | 신규 합성 검증 및 오류 경로, 기존 218과 별도 |
| 기존 Web v2 Adapter | 12/23 | 7/7 PASS | Node 모의 전송, 실제 R6 전체 검증 아님 |
| DATA / Analytics 계약 | 12/23 | 공통 32열 일치, 차트 8/8·JSON 배열 9/9 규격 검토 수용 | 내부 계약 확인; 실데이터·PBIX 동등성 검증 아님 |
| ALIGN-01 수정 전 동결본 독립 R4 | 12/23 | 44 PASS / 4 FAIL | v2 연결·차트·조건·진입/복귀·Windows 실행기 등 확인; 동일 Reset 오류 4개 경로 |
| DOMI 수동 시연 | 12/23 | 8/8 화면·기능 확인 보고 | 수정 전 ALIGN-01 V2 핵심 사용자 시연; 개별 기술·보안·실기기 전수 시험 아님 |
| RESET FIX1 FE 자체 시험 | 12/23 | 8/8 PASS | Reset 집중 범위 |
| RESET FIX1 독립 집중 재시험 | 12/23 | 54/54 PASS · FAIL 0 | C08/CHOICE 양방향, 4조건·Reset·재진입, 해시/Console/CSP/Network 등 해당 시험 범위 |
| R6 Overall / Production | 12/23 | PARTIAL / HOLD | 전체 실기기·실데이터·콘텐츠·공개판·운영 검증 별도 |

### DEV-12 Scoped Technical Integration QA — 별도 결과

2026-12-23 KST DOMI / BASECAMP 인계 결과이며 이번 문서 작업에서 기술 QA를 반복하지 않았습니다.

| 항목 | 전달된 결과 | 범위 |
| --- | --- | --- |
| Scoped Technical Integration QA | PASS | 승인 소스의 집중 기술 통합 검증 |
| Approved Source Integrity | 13/13 | Backend 8개·Frontend 5개 |
| Backend Health | 4/4 PASS | Health 검증 범위 |
| Frontend Module Smoke Test | 7/7 PASS | 모듈 Smoke 범위; 실제 브라우저 통합 실행 아님 |
| 신규 P0 결함 | 검증 범위 내 발견되지 않음 | 전수 무결함 보장 아님 |
| Overall Integration Readiness | PARTIAL | 신규 환경 설치·실제 브라우저 통합 실행·실데이터 검증 완료 아님 |
| DEV-INTEG-DOC-01 | PR #10 MERGED (2026-12-24) | 기존 문서 Commit·Push 및 리뷰·승인 이력은 PR #10 참조 |

[PR #10](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/10)은 `docs/develop-integration-status` → `develop` 문서 PR이며 MERGED입니다. 기존 DEV-INTEG-DOC-01 및 R1의 실제 실행·리뷰·승인 이력은 PR #10에서 확인합니다. main 소스 통합의 최종 Merge 증거는 PR #11에서 확인합니다. 신규 문서 작업 DEV-01/02-POST-RELEASE-DOC-01의 후속 실행·승인 이력은 해당 작업 PR이 생성된 뒤 그 PR에서 확인하며, 이 README만으로 해당 작업의 Stage·Commit·Push·Merge 완료를 판단하지 않습니다.

이 결과는 위 역사적 Backend·Web Adapter·RESET FIX1 QA와 합산하지 않습니다. R6 Overall QA는 PARTIAL, Public Edition Runtime은 BLOCKED이며 Real Data Integration 및 Production Deployment는 HOLD입니다.

### Defect & Fix

| 결함 | 수정 및 상태 |
| --- | --- |
| 기존 G3 DEFECT-01/02 | C08 조건 공유·C05 CSP 해결 후 기존 R2 PASS 유지 |
| ALIGN-01 | v1 전용 검증기로 인해 v2 Manifest가 거부된 문제, 기존 v2 Adapter를 재사용하여 연결 수정 |
| ALIGN-01-RESET-01 | 초기화에서 두 조건이 ON으로 남는 문제; OFF(00)로 수정, FIX1 독립 54/54 PASS 후 BASECAMP 공식 종결 |
| CIN-ESC-01 | 안내창 Escape·포커스·도시 복귀 결함 관련 기존 종결 유지; FIX1에서 재시험하지 않음 |

초기 FAIL 기록은 삭제하지 않고 수정 및 재시험 결과와 별도로 보존합니다. C08과 CHOICE의 Reset은 합성 선택 모델 12개 전체(조건 00)로 복원되며, 첫 진입 기본 상태 11은 그대로 유지합니다. 합성 조건 조합 00/10/01/11 및 양방향 상태 공유가 집중 재시험에서 확인됐습니다.

RESET FIX1 독립 시험은 Windows/Chrome 159, 1440×900 Reduced Motion, 별도 루프백 서버의 집중 검증입니다. 해당 실행에서 Console 오류·CSP 위반·외부 요청은 0건입니다. 수정에 영향받지 않는 기존 검증 기록은 변경 범위에 근거해 보존합니다. 이 결과를 전체 R6 100% PASS, 물리 모바일 시험, 보안 전수 시험 또는 실데이터 운영 검증으로 확대하지 않습니다.

## 11. Demonstration & Media — 시연 및 콘텐츠

내부 예비발표의 시연 흐름은 INTRO → MAIN CITY → DATA WORLD → CHOICE WORLD(조건·RESET) → NEWS STUDIO → NEWS CINEMA → JOURNAL ARCHIVE → DATA LAB입니다. 12월 24일 예비발표용 내부 합성 시연판을 준비했으며 발표 시간과 방식은 공식 공지에 따릅니다.

- 약 5분 웹 시연 영상은 실제 웹 기능과 개발 성과를 기록하기 위한 별도 최종 산출물입니다.
- 약 1분 AI 뉴스 영상은 기사·데이터·장면표·대본 및 AI 생성 표시를 포함하는 뉴스 콘텐츠입니다.
- 기사·영상·저널의 실제 내용, 재생·열람 및 출처·이용권·수치 일치는 최신 승인 산출물을 인수한 다음 확인합니다.
- 공개 승인된 시연 URL, 영상, 웹 이미지 또는 데이터 다운로드 링크가 확정되지 않았으므로 제공하지 않습니다.

## 12. GitHub Workflow — 공개 저장소 운영

운영 정책: **PUBLIC**. 저장소 접근 가능 여부와 코드·데이터·이미지·기사·영상의 이용 권리는 서로 다릅니다.

```mermaid
flowchart LR
    A["Feature / Fix / Docs Branch"] --> B["구현 및 시험 / CHANGELOG"]
    B --> C{"Allowlist / 권리 / Git 승인"}
    C -->|승인| P["Commit / Push / PR"]
    C -->|미승인| H["보류"]
    P --> R["작성자 외 1명 이상 Review"]
    R --> D["승인 Merge to develop"]
    D --> Q["통합 QA / 원격 SHA 확인"]
    Q --> M["develop to main PR"]
    M --> T["Review 및 사람 승인"]
    T --> S["main 안정 기준선"]
```

- 개발 기준은 develop, 안정 기준선은 main, 작업은 승인된 feat/·fix/·docs/·test/ 등 업무별 브랜치에서 수행합니다.
- 정확한 허용 경로와 해시를 Stage 전에 확인하고 Commit·Push·PR·Merge는 해당 단계의 승인 및 작성자 외 1명 이상 리뷰 절차를 따릅니다.
- main/develop 직접 Push, Force Push, 무단 Merge, 무단 배포는 금지합니다. 실제 보호 설정이나 CI 적용 여부는 별도 확인하며 팀 운영 규정만으로 강제 기능이 설정된 것으로 간주하지 않습니다.
- Commit 메시지와 CHANGELOG에 변경 범위 및 실제 시험 결과를 기록합니다. Backend/Frontend Feature Branch 등록과 PR #6·#8·#9의 독립 리뷰·병합 이력을 구분해 보존합니다. 세 PR과 후속 PR #10의 develop Merge 및 PR #11의 main 소스 통합은 COMPLETE입니다. Scoped Technical QA PASS, Overall Integration Readiness PARTIAL을 유지하며 각 작업의 실제 실행·리뷰·승인 이력은 해당 PR에서 확인합니다.

PR #6의 2026-12-21 R9B 기록은 당시 상태로 보존합니다. 당시 payload v1 기준과 v2 계약 검토 대기, Backend 107 PASS 및 Frontend 비브라우저 33 PASS·브라우저 14 PASS 보고는 이후 v0.4 계약 및 합성 v2 검증 기록과 시점을 구분합니다. 공동 콘텐츠 제작 역할, 내부 자료의 제한된 접근, 단계별 수동 승인·교차 리뷰 원칙을 유지합니다. 당시 저장소 보호 규칙·Ruleset 미설정 및 자동 CI 실행 기록 미확인 보고는 역사적 관찰이며, 이번 문서 작업에서 설정을 재조회하거나 변경하지 않았습니다.

기존 관리 문서: [CONTRIBUTING.md](CONTRIBUTING.md) · [AGENTS.md](AGENTS.md) · [PR Template](.github/pull_request_template.md) · [CHANGELOG.md](CHANGELOG.md).

## 13. Data Sources, Rights & Security

Steam 관련 수집·관측 자료의 출처, 수집일, 관측 조건, 기준 연도, 제외 사유, 이용 조건, 방법 및 한계를 데이터 관리 기준으로 기록합니다. 최종 승인된 실제 데이터의 세부 인용 정보는 검수 이후 추가합니다.

- 승인된 코드와 문서·테스트 코드·공개 적격 경량 자료만 GitHub 등록 대상으로 검토합니다. 미승인 이미지·실데이터·합성 Fixture·QA ZIP·PBIX·뉴스 미디어·내부 저장 링크 또는 내부 원본을 공개하지 않습니다.
- API Key, Token, 실제 `.env`, 비밀번호 및 인증정보, 개인정보를 Git과 공개 PR/Issue에 기록하지 않습니다. `.env.example`은 비밀 없는 예시로만 관리합니다.
- `.gitignore`는 추적 방지를 돕는 수단이며 기존 Git 이력을 삭제하지 않습니다. Stage 전 권한과 내용 검토가 필수입니다.
- 코드 라이선스와 외부 데이터·콘텐츠 이용권이 확인되기 전 임의로 MIT 등 라이선스를 부여하거나 제3자의 사용 권리를 보장하지 않습니다.
- 오류·보안 문제나 의도하지 않은 공개 가능성을 발견하면 추가 공개를 중단하고 승인된 내부 채널에 보고합니다.

관련 문서: [SECURITY.md](SECURITY.md), [DATA_QUALITY.md](docs/DATA_QUALITY.md), [FACT_CHECK.md](docs/FACT_CHECK.md), [QA_GUIDE.md](docs/QA_GUIDE.md), [QA_REPORT.md](docs/QA_REPORT.md). 이 DATA/QA 문서 4개는 승인 main/develop 기준에 실제 존재하므로 저장소 상대 링크로 연결했습니다. 문서 존재 및 main 소스 통합은 전체 QA 완료나 공개 실행판·운영 배포 승인을 뜻하지 않습니다.

## 14. Current Status & Limitations — 현재 상태 및 한계

2026-12-24 KST 승인 기준입니다. 신규 공식 이름 표기는 김형석이며 영문이 필요한 경우 Hyung-suk Kim을 사용합니다. 과거 DOMI 표기의 QA·승인 이력은 당시 원문으로 보존합니다.

| 영역 | 상태 |
| --- | --- |
| G1 개발 기준 | APPROVED |
| G2 Data Contract v0.4 | 팀 승인 확인 / 최종 실데이터 자격·이용권 별개 |
| G3 합성 기술 검증 | 기존 독립 R2 PASS 유지 |
| R6 RESET FIX1 | Internal Presentation Edition APPROVED / TECHNICAL FREEZE / 공식 결함 종결 |
| R6 전체 기능·실기기·최종 콘텐츠 | PARTIAL / 일부 NOT TESTED |
| G4 실데이터 연동 | HOLD |
| Power BI 실데이터 / 최신 콘텐츠 인수 | HOLD / 검증 대기 |
| GitHub Public 저장소 | PUBLIC / Backend 8개·Frontend 5개 Feature Branch Commit / Push COMPLETE |
| Backend PR #8 / Frontend PR #9 | MERGED / 독립 리뷰·승인 이력 보존 |
| Documentation PR #6 | MERGED |
| DEV-INTEG-DOC-01 / PR #10 | MERGED / 실행·리뷰·승인 이력은 PR #10 참조 |
| DEV-INTEG-DOC-01-R1 | 실행 상태 문구 및 이력 시점 정정 / 실제 실행·승인 이력은 [PR #10](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/10) 참조 |
| develop Merge / Main Source Integration (PR #11) | COMPLETE / COMPLETE |
| DEV-01/02-POST-RELEASE-DOC-01 | 문서 상태 정정 / 후속 실행·승인 이력은 해당 작업 PR 참조 |
| DEV-12 Scoped Technical Integration QA | PASS / 소스 무결성 13/13 · Health 4/4 · FE Module Smoke 7/7 |
| Overall Integration Readiness | PARTIAL |
| Public Edition 실행판 | BLOCKED |
| Production Deployment | HOLD |

- 실데이터 전체 적격 본편 수 및 10,000행 충족은 확인되지 않았습니다.
- 가격·언어·리뷰의 현재 관측값은 과거 시계열이 아닙니다. 리뷰는 판매량·매출·동시접속자 또는 품질의 직접 지표가 아닙니다. 상관과 인과를 구분합니다.
- 지역 필터는 검증된 지역 자료 또는 강사가 승인한 대체 기준을 따릅니다. 한국 지역 원화 조건의 실제 공개는 자료 검증이 선행됩니다.
- 데이터 누락 후 재진입 차단은 독립적으로 NOT TESTED입니다. 물리 모바일, Safari/Firefox, 기타 기기, 최종 실제 MP4/오디오, 장시간 성능, 실데이터 및 전체 공개 앱 실행은 후속 검증 대상입니다.
- PUBLIC 저장소와 동결된 내부 시연판을 혼동하지 않습니다. 공개 승인된 R6 실행판과 Production URL은 없습니다.

## 15. Final Delivery — 일정 및 후속 검토

| 날짜 (KST) | 계획과 현재 범위 |
| --- | --- |
| 12/23 | 내부 기술 동결·예비발표 시연 준비; PR #6/#8/#9 MERGED 및 develop 통합 완료; DEV-12 Scoped QA PASS / Overall PARTIAL; DEV-INTEG-DOC-01 기존 Commit·Push 및 PR #10 생성 완료·독립 문서 리뷰와 별도 Merge 승인 대기; R1 문서 정정·실제 실행 및 승인 이력은 PR #10 참조; main Release PENDING |
| 12/24 | 예비발표 예정; 공식 발표 구성 및 시간 확인 |
| 12/24 마일스톤 | PR #10·#11 MERGED; Main Source Integration COMPLETE; main/develop 공통 Tree·승인 소스 13/13·등록 파일 39개 확인. Public Edition Runtime BLOCKED, 실데이터·운영 배포 HOLD 유지 |
| 12/25–28 | 승인 범위 내 산출물·콘텐츠·최종 사용자 검증, 제출·배포 준비 |
| 12/29 | 최종발표 예정 |

기획·요구사항·일정·UI·시스템·데이터/API 설계, 소스·데이터 구조·GitHub, 시험 및 오류 수정, 사용자 실행 방법, 시연 영상, 최종 결과보고서·발표자료·포트폴리오를 각 담당자의 승인 결과와 대조합니다. README는 해당 산출물이나 제출 승인을 대신하지 않습니다.

**TEAM PENTAGON · Evidence before conclusions.**  
**BUILD. VERIFY. DEMONSTRATE. DELIVER.**
