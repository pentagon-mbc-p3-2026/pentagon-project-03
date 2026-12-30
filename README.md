# TEAM PENTAGON

**MBC AI Data Journalism Project 03 · Steam Data Analytics & Interactive News Platform**

> **게임은 많아졌는데, 우리의 선택권도 넓어졌을까?**  
> Steam 데이터로 살펴보는 게임 시장 변화와 한국 소비자의 선택 환경.

[**웹사이트 접속 — Google Cloud Run**](https://pentagon-project-03-526679508535.asia-northeast3.run.app/) · [사용자 매뉴얼](#user-manual) · [전체 매뉴얼 MD](PENTAGON_WEBSITE_USER_MANUAL_20261229_v1.2_FINAL_REVIEW.md) · [시연 영상](#website-demo) · [기술 문서](#technical-docs) · [변경 이력](CHANGELOG.md)

**Live URL:** [https://pentagon-project-03-526679508535.asia-northeast3.run.app/](https://pentagon-project-03-526679508535.asia-northeast3.run.app/)

| 프로젝트 기간 | 분석 기간 | 서비스 상태 |
| --- | --- | --- |
| 2026.12.14–12.29 · 72시간 | 2017–2026 (2026 부분 연도) | 2026.12.29 HTTPS 접속 확인 · 자료 공개 적격성 별도 검수 |

**Final integration · 2026.12.29 KST**  
**README 통합본 v1.2 · [PR #22](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/22) 이미지 복구 반영 · 2026.12.30 확인**
도시를 탐색하며 데이터 시각화, 소비자 선택 조건, 뉴스 기사, AI 뉴스 영상, 뉴스저널 및 데이터 검증 정보를 연결하는 인터랙티브 데이터 저널리즘 웹 플랫폼입니다.

> **자료 해석 및 이용 안내:** 현재 서비스는 HTTPS로 접속 가능하나 R18 집계 데이터에는 내부 검수 프로필과 `publication_approved=false`가 유지됩니다. 기술적 접근 가능 여부는 자료의 외부 공개·재배포 승인이나 최종 데이터 적격성 인증을 뜻하지 않습니다. 화면의 수치는 조사 범위와 분모를 확인하여 해석하세요.

---

## 목차 · Contents

- [01. 프로젝트 소개](#overview) · [02. 연구 질문](#research) · [03. 제작진](#team)
- [04. 핵심 발견](#findings) · [05. 웹 Showcase](#showcase) · [06. 사용자 매뉴얼](#user-manual) · [07. 데이터 시각화](#visualization)
- [08. 시스템 아키텍처](#architecture) · [09. 기술 스택](#stack) · [10. 데이터 계약·데이터맵·ERD](#data-model)
- [11. 저장소 구조](#repository) · [12. 실행](#getting-started) · [13. QA](#testing) · [14. GitHub·배포](#workflow)
- [15. 출처·권리·보안](#rights) · [16. 산출물·기술 문서](#technical-docs) · [17. 상태·한계](#status) · [18. 개발 이력·인계](#history)

> 문서 패키지 안내: README와 [전체 사용자 매뉴얼](PENTAGON_WEBSITE_USER_MANUAL_20261229_v1.2_FINAL_REVIEW.md)은 동일한 이미지 폴더를 참조합니다. 새 화면 기록 및 매뉴얼용 주석·QR은 `docs/assets/manual-review/`에 배치했으며 기존 Showcase 이미지와 시연 영상은 보존합니다. 2026.12.29 개발 담당자가 신규 매뉴얼 캡처 32장 및 README 수록 자료의 외부 공개 승인을 확보했다고 보고했습니다. 이 승인은 README에 표시되는 자료 범위이며 R18 원천 자료 재배포 또는 운영 배포의 추가 승인으로 확대하지 않습니다. 코드·기술 문서 상대 링크는 공식 저장소에서 연결되며, 문서 패키지에는 전체 코드·문서를 복제하지 않습니다.

<a id="overview"></a>

## 01. Project Overview — 프로젝트 소개

프로젝트의 목표는 공급이 늘어난 게임 시장에서 한국 소비자가 **실제로 선택할 수 있는 범위**를 데이터로 탐구하는 것입니다. 순위나 게임 추천 대신 공급 다양성, 경제적 접근성, 언어 접근성, 이용자 평가를 함께 살펴보고 근거와 불확실성을 공개하는 뉴스 경험을 구성했습니다.

TEAM PENTAGON은 데이터 분석과 뉴스 콘텐츠, 인터랙티브 도시 탐색을 연결한 데이터 저널리즘 프로젝트입니다. 단순 추천이나 게임 순위가 아닌, 공급과 소비자 접근성의 차이를 근거와 함께 보여주는 것이 목적입니다.

| 과제 | 구현 및 검토 범위 |
| --- | --- |
| 데이터 저널리즘 | 최근 10년 후보·표본 분석, 정식 본편 자격 검수 및 출처 표시 |
| 사용자 경험 | MATRIX INTRO → CYBERPUNK CITY → 시민 문답과 6개 WORLD |
| 시각화 | C01~C08 및 조건별 선택 탐색 |
| 뉴스 콘텐츠 | 기사 HTML/PDF, AI 뉴스 영상·대본·AI 표시, 뉴스저널 PDF |
| 엔지니어링 | 데이터 계약·무결성, 읽기 전용 HTTP, Git/PR, QA 및 HTTPS 접근 확인 |

기간: 2026.12.14–29, 교육 과정 72시간. 2026년 12월 29일 기준 기술 통합을 문서화합니다. 데이터 자격·이용권·최종 제출 승인은 별도입니다.

<a id="research"></a>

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

<a id="team"></a>

## 03. Team & Responsibilities — 제작진

| 이름 | 역할 | 기여 |
| --- | --- | --- |
| 박찬흠 | Team Leader / Data | 팀 운영, 데이터 수집·정제·검증, 데이터 사전, 기사·저널 및 발표 자료 취합 |
| 김태윤 | Analytics | 통계 분석, Power BI, 시각화·수치 교차 검수 |
| 김형석 (Hyung-suk Kim) | Development | 웹 설계, UI/UX, Frontend, Backend, GitHub, 데이터·콘텐츠 연동, 통합 QA, 배포 및 기술 문서 |
| 정세윤 | News Content | AI 뉴스 영상·콘텐츠 공동 제작·검수 |
| 이진욱 | News Content | AI 뉴스 영상·콘텐츠 공동 제작·검수 |
| 전원 | Collaboration | 분야 간 교차 검수, 인계 및 발표 |

ChatGPT(CT)와 Codex는 개발 설계·코딩 보조·검산·QA 및 문서 작성에 활용했습니다. AI 뉴스의 생성형 이미지·영상/TTS 제작 정보와 대본은 NEWS CINEMA에서 확인할 수 있습니다. 사람의 연구 판단·제작 기여·권리 승인·최종 검수를 AI가 대신하지 않습니다.

<a id="findings"></a>

## 04. Key Findings — 데이터로 읽는 선택 환경

다음은 웹에 연결된 R18 검수용 집계값입니다. 출시 후보 집단과 KR55 조사 표본을 합산하지 않으며 전체 Steam 시장을 대표하는 비율로 해석하지 않습니다.

| 관측 지표 | 결과 | 기준 |
| --- | ---: | --- |
| 출시 후보 합계 | **136,575개** | H-008 · 2017–2026, 기준일 2026.12.13 |
| 2만원 이하 가격 조건 충족 | **34/54 (63.0%)** | KR55 · 2026.12.15, KR/KRW 관측 |
| 한국어 메뉴 지원 확인 | **29/54 (53.7%)** | 동일 KR55 조사 표본 |
| 두 조건 동시 충족 | **22/54 (40.7%)** | 동일 표본 · 관측된 교집합 |

한국어 메뉴 지원과 예산 조건을 모두 충족하는 22개는 전체 54개 대비 40.7%, 예산 조건을 충족한 34개 대비 64.7%입니다. 두 비율은 분모가 다릅니다.

```mermaid
flowchart LR
    A["조사 표본 54개"] --> B["2만원 이하 34개"]
    A --> C["가격 초과 15개"]
    A --> D["가격 미확인 5개"]
    B --> E["메뉴 지원 22개"]
    B --> F["메뉴 미지원 3개"]
    B --> G["메뉴 미확인 9개"]
```

두 조건을 순차 적용한 예입니다. 확정 제외 18개와 판단 미확인 14개는 서로 다르며, 미확인을 제외 또는 0으로 처리하지 않습니다. 이는 특정 표본에서 관찰된 접근 조건이지 원인·효과의 증명이나 적격 본편 전체에 대한 결론이 아닙니다.

**C01 연도별 출시 후보 — 2017–2026 (H-008, 2026.12.13 기준)**

각 █는 약 1,000개 후보를 나타냅니다(막대 길이는 반올림). 우측 수치가 정확한 값입니다. 2026년은 부분 연도입니다.

```text
2017   ██████                              5,888
2018   ███████                             7,406
2019   ███████                             7,214
2020   █████████                           8,723
2021   ██████████                         10,348
2022   ███████████                        11,306
2023   █████████████                      13,227
2024   ██████████████████                 17,992
2025   ██████████████████████             21,565
2026 * █████████████████████████████████  32,906
```

*합계 136,575개. 후보 집계이며, 최종 적격 게임 수가 아닙니다. 2026년을 완전한 연도로 다른 해와 단순 비교하지 않습니다.*

| 한국어 기능 | 지원 확인 | 미지원 확인 | 미확인 | 지원 확인 비율 |
| --- | ---: | ---: | ---: | ---: |
| 메뉴 | 29 | 5 | 20 | 53.7% |
| 자막 | 16 | 18 | 20 | 29.6% |
| 음성 | 7 | 27 | 20 | 13.0% |

KR55 54개 동일 가격·언어 표본(2026.12.15 관측). 미확인을 미지원으로 합치거나 전체 Steam 시장의 비율로 일반화하지 않습니다.

<a id="showcase"></a>

## 05. Website Showcase — 인터랙티브 뉴스 경험

MATRIX INTRO에서 연구 질문을 만나고, CYBERPUNK CITY에서 시민 문답과 6개의 WORLD를 선택합니다. 각 공간의 시각적 세계관과 콘텐츠가 연결되어 숫자·기사·영상·근거를 하나의 탐색 흐름으로 경험할 수 있게 설계했습니다.

> 아래 9개 스크린샷과 시연 영상은 기존 저장소에 등록된 **2026.12.24 내부 시연 자료**입니다. 당시 합성 검증용 데이터와 시연 콘텐츠를 포함하므로 12.29 운영판의 실제 수치·화면과 동일하다고 보지 않습니다. 현재 조작 방법은 아래 [사용자 매뉴얼](#user-manual)을 참고하세요.

### MATRIX INTRO

![MATRIX INTRO](docs/assets/screenshots/01-matrix-intro.webp)

핵심 연구 질문과 한글 문자 기반 인트로. ENTER로 도시 탐색을 시작합니다.

### MAIN CITY — CYBERPUNK CITY

![MAIN CITY — CYBERPUNK CITY](docs/assets/screenshots/02-main-city.webp)

도시 간판을 선택해 서로 다른 시각적 세계관을 가진 콘텐츠 공간으로 이동합니다.

<a id="website-demo"></a>

### Website Demo — 웹사이트 시연 영상

[![웹사이트 시연 영상 썸네일 — MAIN CITY](docs/assets/screenshots/02-main-city.webp)](docs/assets/demo/pentagon-demo-480p.mp4?raw=true)

[웹사이트 시연 영상 보기 · 2분 46초 · 480p · 20.7 MB](docs/assets/demo/pentagon-demo-480p.mp4?raw=true)

기존 내부 시연본입니다. 5~10분 최종 기능 시연 제출용 영상 및 약 1분 AI 뉴스 콘텐츠와 구분합니다.

### CITIZEN VOICES

![CITIZEN VOICES](docs/assets/screenshots/03-citizen-voices.webp)

시민 관점의 안내 질문을 탐색하고 관련 WORLD로 연결됩니다. 문답은 실제 시민 조사 응답이나 실시간 AI 상담이 아니라 사이트 탐색을 위한 안내 콘텐츠입니다.

### DATA WORLD — LOST KINGDOM

![DATA WORLD](docs/assets/screenshots/04-data-world.webp)

연도·장르·가격·언어·리뷰·선택권을 8개 차트로 분석합니다. 위 화면의 수치는 당시 합성 검수 예시입니다.

### CHOICE WORLD — PIXEL PLANET

![CHOICE WORLD](docs/assets/screenshots/05-choice-world.webp)

예산·한국어 메뉴 조건을 조합하고 선택 가능·확정 제외·미확인을 구분합니다. 위 화면의 수치는 당시 합성 검수 예시입니다.

### NEWS STUDIO — THE WASTELAND

![NEWS STUDIO](docs/assets/screenshots/06-news-studio.webp)

기사 목록·본문·PDF와 관련 데이터 차트로 연결되는 뉴스 공간입니다.

### NEWS CINEMA — DREAM WORLD

![NEWS CINEMA](docs/assets/screenshots/07-news-cinema.webp)

약 1분 AI 뉴스 영상과 한국어 자막 안내·대본·AI 제작 정보를 제공하는 영상 공간입니다.

### JOURNAL ARCHIVE — TOY UNIVERSE

![JOURNAL ARCHIVE](docs/assets/screenshots/08-journal-archive.webp)

12쪽 뉴스저널 PDF를 읽고 저장할 수 있는 아카이브입니다.

### DATA LAB — DATA MATRIX

![DATA LAB](docs/assets/screenshots/09-data-lab.webp)

데이터 출처·방법·구조·검증·한계·제작진을 확인하는 연구실입니다.

<a id="user-manual"></a>

## 06. Website User Manual — 웹사이트 사용자 매뉴얼

2026.12.29 사용자 매뉴얼 v1.2의 주요 이용 절차를 README 안에서 바로 확인할 수 있도록 정리했습니다. 06~07절에 신규 캡처 32장을 배치했으며, 각 접이식 화면 기록을 펼쳐 확인합니다. 개발 담당자가 신규 캡처 32장의 README 수록 및 외부 공개 승인을 확보했다고 보고했습니다. PR #21에서 README와 전체 매뉴얼 MD가 Main에 병합되었습니다. 12.29 GitHub 화면에서 일부 Markdown·Mermaid 및 기존 Showcase는 정상 표시됐으나 신규 캡처 경로 누락(404)이 확인됐습니다. [전체 사용자 매뉴얼](PENTAGON_WEBSITE_USER_MANUAL_20261229_v1.2_FINAL_REVIEW.md)과 README가 `docs/assets/manual-review/`를 공유합니다. PR #22 병합 후 README에서 매뉴얼 캡처 32장이 모두 로드됐습니다.

### 1. 처음 이용할 때

1. [공식 HTTPS 주소](https://pentagon-project-03-526679508535.asia-northeast3.run.app/)를 PC 또는 모바일 브라우저에서 엽니다.
2. MATRIX INTRO의 **ENTER**를 선택합니다. 전환 중에는 인트로 건너뛰기 또는 Esc를 활용합니다.
3. CYBERPUNK CITY에서 원하는 간판을 클릭하거나 터치합니다. 좁은 화면에서는 도시 아래 빠른 탐색 메뉴를 활용합니다.
4. WORLD 안에서 상세 항목을 선택하고, 닫기·도시로 복귀·Esc를 사용해 이전 화면으로 이동합니다.
5. DATA LAB에서 수치의 출처·분모·해석 범위를 확인합니다. 배경음은 사용자 선택으로 켜고, 움직임이 부담되면 모션 감소를 선택합니다.

```mermaid
flowchart TD
    I["MATRIX INTRO · ENTER"] --> C["CYBERPUNK CITY"]
    C --> Q["CITIZEN VOICES"]
    C --> D["DATA WORLD"]
    C --> W["CHOICE WORLD"]
    C --> S["NEWS STUDIO"]
    C --> N["NEWS CINEMA"]
    C --> J["JOURNAL ARCHIVE"]
    C --> L["DATA LAB"]
    D <--> W
    S <--> N
    J --> S
    L --> D
    L --> W
    C --> X["EXIT · INTRO"]
```

![MATRIX INTRO — ENTER 시작](docs/assets/manual-review/shot_09.jpg)

*MATRIX INTRO — ENTER 시작 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![CYBERPUNK CITY — 월드 탐색](docs/assets/manual-review/shot_10.jpg)

*CYBERPUNK CITY — 월드 탐색 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

### 2. 시민 문답과 6개 WORLD 사용법

| 공간 | 이용 방법 |
| --- | --- |
| CITIZEN VOICES | 시민 또는 시민 문답을 선택 → 주제 선택 → 답변 보기/다음 질문 → 관련 월드. 닫기 × 또는 Esc. |
| DATA WORLD | C01~C08 버튼 → 차트 오브젝트 선택 → 상세 수치·출처 확인 → 이전/다음·그래프로 돌아가기. −/＋와 시점 초기화로 표시 범위를 조절합니다. |
| CHOICE WORLD | 2만원 이하(KRW)·한국어 메뉴 지원 확인란 → 세 결과 섬을 선택 → 상세 설명 카드와 다음 차원 → 섬으로 돌아가기. 초기화로 조건 해제. C03/C05/C08과 연결됩니다. |
| NEWS STUDIO | 기사 읽기 → 본문 스크롤 → 기사 PDF 또는 원문 전체 열람 → 관련 C05/C08 차트. 목록으로 복귀할 수 있습니다. |
| NEWS CINEMA | 재생 → 탐색 막대/음량/FULL FRAME → 자막 안내·대본·AI 제작 정보 → 관련 기사. 안내창을 먼저 닫은 뒤 도시로 복귀합니다. 한국어 자막은 영상에 삽입된 자막입니다. |
| JOURNAL ARCHIVE | 표지 또는 뉴스저널 펼치기 → PDF 열람/다운로드 → 브라우저 뷰어의 페이지·확대·인쇄 기능 활용. 기사/영상관으로도 이동 가능합니다. |
| DATA LAB | 데이터 출처 → 분석 방법 → 데이터 구조 → 데이터 검증 → 분석의 한계 → 제작진. 검증 결과와 공개 승인 상태가 다른 개념임을 확인합니다. |

### 3. 화면 지도 · 인터랙션 구조 (Site Map & UX Mockup)

아래 도식은 화면 구성과 사용자 동선을 설명하는 **논리적 와이어프레임**입니다. 실제 화면 디자인은 위 Showcase와 바로 아래 실물 캡처를 기준으로 확인합니다. 지리적 지도는 프로젝트의 분석 범위에 해당하지 않으므로 사이트 탐색 지도를 제공합니다.

```mermaid
flowchart TB
    subgraph CITY["CITY — 탐색 화면 구성"]
      TOP["공통 안내 / EXIT"]
      MAIN["도시 장면 · 클릭 가능한 간판"]
      FAST["모바일 하단 · 6 WORLD 바로가기"]
      TOP --- MAIN --- FAST
    end
    MAIN --> VOICE["시민 문답 · 질문 / 답변"]
    MAIN --> CHART["DATA WORLD · 8차트 / 상세"]
    MAIN --> CHOICE["CHOICE WORLD · 조건 / 결과"]
    MAIN --> CONTENT["NEWS STUDIO · 기사 / PDF"]
    MAIN --> MOVIE["NEWS CINEMA · 플레이어 / 대본"]
    MAIN --> JOURNAL["JOURNAL ARCHIVE · 저널 / PDF"]
    MAIN --> LAB["DATA LAB · 출처 / 방법 / 한계"]
    VOICE --> BACK["닫기 / Esc / 도시 복귀"]
    CHART --> BACK
    CHOICE --> BACK
    CONTENT --> BACK
    MOVIE --> BACK
    JOURNAL --> BACK
    LAB --> BACK
```

### 4. CITIZEN VOICES — 시민 문답

시민을 선택하고 안내 질문을 읽은 뒤 답변에 연결된 관련 콘텐츠를 탐색합니다.

<details>
<summary>시민 문답 화면 2장</summary>

![시민 문답 — 질문 목록](docs/assets/manual-review/shot_11.jpg)

*시민 문답 — 질문 목록 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![시민 문답 — 데이터 수집 관련 답변](docs/assets/manual-review/shot_12.jpg)

*시민 문답 — 데이터 수집 관련 답변 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

### 5. DATA WORLD — 데이터 탐색

C01~C08을 선택하고 차트의 세부 항목을 읽습니다. 상세창에서 관측 조건과 수치를 구분합니다. 전체 차트, 해석법 및 16장의 화면 기록은 [07. 데이터 시각화](#visualization)에 통합했습니다.

### 6. CHOICE WORLD — 조건 실험

같은 KR55 54개 표본에서 비교한 R18 집계 결과입니다.

| 적용 조건 | 선택 가능 | 확정 제외 | 미확인 | 전체 대비 선택 |
| --- | ---: | ---: | ---: | ---: |
| 조건 없음 | 54 | 0 | 0 | 100.0% |
| 2만원 이하 | 34 | 15 | 5 | 63.0% |
| 한국어 메뉴 | 29 | 5 | 20 | 53.7% |
| 두 조건 모두 | 22 | 18 | 14 | 40.7% |

- 물의 차원: 조건을 충족하는 게임을 탐색합니다.
- 용암의 차원: 충족하지 않는 것으로 확인된 게임을 탐색합니다.
- 자수정 동굴: 가격·메뉴 등 판단 정보가 부족한 게임을 확인합니다.
- 초기화하면 54개 전체로 돌아갑니다. 같은 표본에서 결과 세 범주의 합은 54개입니다.

> 알려진 문구 불일치: v1.2 매뉴얼의 운영 UI 관측에서 3개 차원의 하단에 ‘합성 예시 54건’이 남아 있었습니다. 실제 R18 집계값과 문구가 일치하지 않으므로 별도 수정 검토 대상입니다. 설명서나 README 개정은 운영 코드 수정과 동일하지 않습니다.

![CHOICE WORLD — 2만원 이하 및 한국어 메뉴 조건 선택](docs/assets/manual-review/shot_06.jpg)

*CHOICE WORLD — 2만원 이하 및 한국어 메뉴 조건 선택 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

### 7. NEWS STUDIO — 기사 읽기

기사 목록에서 항목을 선택해 본문을 읽습니다. 기사 PDF/전체 열람은 브라우저의 기능 제한을 고려해 이용합니다.

<details>
<summary>기사 목록 및 상세 화면 2장</summary>

![NEWS STUDIO — 기사 목록](docs/assets/manual-review/shot_13.jpg)

*NEWS STUDIO — 기사 목록 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![NEWS STUDIO — 기사 상세](docs/assets/manual-review/shot_14.jpg)

*NEWS STUDIO — 기사 상세 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

### 8. NEWS CINEMA — AI 뉴스 영상

재생 버튼으로 영상을 시작한 뒤 탐색·전체화면·자막을 사용합니다. 대본·AI 활용 정보·자막 안내창은 각각 확인할 수 있습니다. 12월 29일 매뉴얼에서는 세 안내창 및 초기 재생 구간(0.24초에서 7.97초)을 확인했으며, 전체 영상·음향의 완전한 재시험은 아닙니다.

![NEWS CINEMA — AI 뉴스 영상 화면](docs/assets/manual-review/shot_31.jpg)

*NEWS CINEMA — AI 뉴스 영상 화면 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

### 9. JOURNAL ARCHIVE — 저널 읽기

표지 및 보기 버튼으로 뉴스저널을 열고 브라우저 PDF 뷰어에서 페이지를 넘깁니다. 다운로드 및 인쇄는 지원 환경에서 이용합니다.

<details>
<summary>뉴스저널과 PDF 뷰어 화면 2장</summary>

![JOURNAL ARCHIVE — 저널 열람](docs/assets/manual-review/shot_07.jpg)

*JOURNAL ARCHIVE — 저널 열람 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![뉴스저널 — PDF 뷰어](docs/assets/manual-review/shot_08.jpg)

*뉴스저널 — PDF 뷰어 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

### 10. DATA LAB — 연구 근거

출처, 분석 방법, 데이터 구조, 한계, 제작진의 정보를 확인합니다. 표본과 후보의 차이 및 승인 상태를 이해하는 근거 화면입니다.

<details>
<summary>DATA LAB 전체 화면 기록 6장</summary>

![DATA LAB — 메인 화면](docs/assets/manual-review/shot_00.jpg)

*DATA LAB — 메인 화면 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![데이터 출처](docs/assets/manual-review/shot_01.jpg)

*데이터 출처 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![분석 방법](docs/assets/manual-review/shot_02.jpg)

*분석 방법 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![데이터 구조](docs/assets/manual-review/shot_03.jpg)

*데이터 구조 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![분석의 한계](docs/assets/manual-review/shot_04.jpg)

*분석의 한계 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![제작진](docs/assets/manual-review/shot_05.jpg)

*제작진 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

### 11. 모바일 · 키보드 · 문제 해결

| 목적 | 사용 방법 |
| --- | --- |
| 모바일 탐색 | 도시 아래 6개 WORLD 빠른 탐색 및 EXIT 버튼을 사용합니다. 상세 내용은 스크롤합니다. |
| 키보드 탐색 | Esc로 열린 안내창·상세 화면을 닫거나 복귀. Tab으로 버튼 탐색, Enter/Space로 선택(지원 요소). |
| 차트 보기 | −/＋, Shift+휠, 시점 초기화. 상세창에서 ←/→로 항목 이동. |
| 화면·데이터 오류 | HTTPS 주소와 연결을 확인하고 새로고침/다시 검증. 검증 실패 시 임의 숫자로 대체하지 않습니다. |
| 소리·성능 | 배경음 켜기/영상 재생을 직접 누르고 기기 음량을 확인합니다. 필요 시 모션 감소를 사용합니다. |
| 기사·PDF | 기사 원문 전체 열람, PDF 열람 또는 다운로드로 대체할 수 있습니다. 모바일 뷰어·인쇄 지원은 브라우저마다 다릅니다. |

매뉴얼에서 Chrome 390×844 뷰포트의 도시 메뉴·조건 선택·복귀를 확인했으나 실제 iPhone/Android 하드웨어에서 전체 기능·음량을 검증한 결과는 아닙니다.

추천 탐색 순서: INTRO → CITY → DATA WORLD(C01/C05/C08) → CHOICE WORLD → NEWS STUDIO → NEWS CINEMA → JOURNAL ARCHIVE → DATA LAB.

<a id="visualization"></a>

## 07. Data Visualization — C01~C08

| ID | 분석 주제 | 조작·해석 | R18 JSON 배열 / 행 |
| --- | --- | --- | --- |
| C01 | 연도별 출시 후보 | 촛불 → 연도별 후보 수. 2026년 부분 연도, 적격 본편 수 아님. | `release_candidates` / 10 |
| C02 | 연도별 장르 비중 | 물약병 → 장르별 비중. 핵심 10장르, 다중장르 1/k 배분. | `genre_share_by_year` / 100 |
| C03 | 유료 게임 가격 분포 | 책 더미 → 가격 구간. 양수 가격 35개, 0원 14개·미확인 5개 별도. | `price_distribution` / 7 |
| C04 | 본편과 선택 DLC 비용 | 열기구 → 본편·추가 DLC 상품의 비용, 최초 비용·주기 구분. 사례별 해석. | `dlc_cost_comparison` / 3 |
| C05 | 한국어 기능별 지원 | 등불 → 메뉴·자막·음성 지원/미지원/미확인. | `korean_support_by_feature` / 3 |
| C06 | 출시연도별 한국어 지원율 | 깃발 → 언어 확인 집단의 지원율. 관측된 현재 지원 상태이지 과거 시점 기록이 아님. | `korean_support_by_year` / 10 |
| C07 | 리뷰 수와 긍정률 | 구슬 → 리뷰 수·긍정률. A20 표본 20개, 산점도 17개·리뷰 0건 3개 분리. 가로축 로그 척도. | `review_comparison` / 20 |
| C08 | 조건별 소비자 선택권 | 장식장 → 표본·선택·제외·미확인. CHOICE WORLD의 조건 비교와 연결. | `choice_funnel` / 3 + `choice_filter_combinations` / 4 |

하단 C01~C08 버튼으로 차트를 전환하고 상세창의 이전·다음 버튼(또는 좌우 방향키)을 사용합니다. Shift+휠 또는 −/＋, 시점 초기화로 차트 보기를 조절합니다.

아래는 12.29 매뉴얼의 실제 차트와 상세 화면입니다. 숫자는 표본·집계 조건을 기준으로 해석합니다. 신규 화면의 README 수록에 대한 외부 공개 승인이 확보되었다는 개발 담당자 보고를 반영했습니다. 원천 자료의 재배포권과 개별 데이터 이용 조건은 별도입니다.

<details>
<summary>C01 · 연도별 출시 후보 — 차트 / 상세 2장</summary>

![C01 — 연도별 출시 후보 차트](docs/assets/manual-review/shot_15.jpg)

*C01 — 연도별 출시 후보 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C01 — 상세 정보](docs/assets/manual-review/shot_16.jpg)

*C01 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

<details>
<summary>C02 · 연도별 장르 구성 — 차트 / 상세 2장</summary>

![C02 — 연도별 장르 구성 차트](docs/assets/manual-review/shot_17.jpg)

*C02 — 연도별 장르 구성 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C02 — 상세 정보](docs/assets/manual-review/shot_18.jpg)

*C02 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

<details>
<summary>C03 · 관측 가격 분포 — 차트 / 상세 2장</summary>

![C03 — 관측 가격 분포 차트](docs/assets/manual-review/shot_19.jpg)

*C03 — 관측 가격 분포 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C03 — 상세 정보](docs/assets/manual-review/shot_20.jpg)

*C03 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

<details>
<summary>C04 · 본편·추가 DLC 비용 — 차트 / 상세 2장</summary>

![C04 — 본편·추가 DLC 비용 차트](docs/assets/manual-review/shot_21.jpg)

*C04 — 본편·추가 DLC 비용 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C04 — 상세 정보](docs/assets/manual-review/shot_22.jpg)

*C04 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

<details>
<summary>C05 · 한국어 기능별 지원 — 차트 / 상세 2장</summary>

![C05 — 한국어 기능별 지원 차트](docs/assets/manual-review/shot_23.jpg)

*C05 — 한국어 기능별 지원 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C05 — 상세 정보](docs/assets/manual-review/shot_24.jpg)

*C05 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

<details>
<summary>C06 · 출시연도별 한국어 지원 — 차트 / 상세 2장</summary>

![C06 — 출시연도별 한국어 지원 차트](docs/assets/manual-review/shot_25.jpg)

*C06 — 출시연도별 한국어 지원 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C06 — 상세 정보](docs/assets/manual-review/shot_26.jpg)

*C06 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

<details>
<summary>C07 · 리뷰 비교 — 차트 / 상세 2장</summary>

![C07 — 리뷰 비교 차트](docs/assets/manual-review/shot_27.jpg)

*C07 — 리뷰 비교 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C07 — 상세 정보](docs/assets/manual-review/shot_28.jpg)

*C07 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

<details>
<summary>C08 · 조건별 선택권 — 차트 / 상세 2장</summary>

![C08 — 조건별 선택권 차트](docs/assets/manual-review/shot_29.jpg)

*C08 — 조건별 선택권 차트 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

![C08 — 상세 정보](docs/assets/manual-review/shot_30.jpg)

*C08 — 상세 정보 — 2026.12.29 사용자 매뉴얼 v1.2 화면 기록.*

</details>

**교차검수 원칙:** 8개 차트는 9개 JSON 배열, 160개 집계·보조 행(C01~C08 본 집계 156 + 조건 조합 보조 4)으로 구성됩니다. 차트 및 BI의 동일 분모·필터, 단위, 관측 기준·AppID를 대조해야 합니다. Power BI 최종 PBIX 동등성은 별도 확인 대상입니다.

<a id="architecture"></a>

## 08. System Architecture — 시스템 아키텍처

**Static-first hybrid · Read-only data serving.** 사전 검증·집계된 JSON과 뉴스 자산을 브라우저에 연결하고, 인터랙션·조건 결과는 브라우저에서 처리합니다. 기본 실행판은 로컬 HTTP 서버를 제공하며 운영 CRUD 서버나 관계형 DB를 새로 구축하지 않았습니다.

```mermaid
flowchart LR
    subgraph DATA["Data & Analytics"]
        R["Steam 관측 자료"] --> C["정제·자격·출처 검증"]
        C --> A["분석 집계·Power BI"]
        A --> J["R18 JSON · 9개 배열"]
    end
    J --> V["Adapter · SHA-256 · Schema"]
    V --> F["HTML/CSS/JS · 6 WORLD"]
    N["기사 HTML/PDF · 저널 PDF · MP4"] --> F
    G["GitHub main · PR 20"] --> L["Python run.py · Local HTTP"]
    G -. "배포용 구성 차이" .-> H["Google Cloud Run · HTTPS"]
    L --> F
    H --> B["PC / 모바일 브라우저"]
    F --> B
```

실선은 논리적인 자료 및 실행 연결을, 점선은 main과 운영 HTML의 차이를 나타냅니다. 운영 컨테이너의 실제 image digest·빌드 이력은 별도 확인합니다. GitHub Pages는 앞선 배포 검토·호환성 시험 대상이었으며 현재 확인된 HTTPS 서비스는 Cloud Run입니다.

### 실행 구조 · Local / HTTPS

```mermaid
flowchart LR
  U["브라우저"] --> H["GET / HEAD"]
  H --> L["로컬 run.py · 127.0.0.1"]
  H --> P["운영 HTTPS · Cloud Run"]
  L --> V["허용 Host / 경로 / SHA 검사"]
  V --> F["HTML · adapter · JSON"]
  V --> M["기사 · 저널 · MP4 Range"]
  P --> R["운영 HTML · 콘텐츠"]
  F --> U
  M --> U
  R --> U
```

로컬 서버의 검증 기능과 운영 배포의 설정은 별도 범위입니다. 운영 URL 응답을 확인한 사실만으로 컨테이너 이미지·소스 전량·로컬과 동일한 보안 정책을 보증하지 않습니다.

### 과거 Backend Foundation & R6 데이터 연결 (12.21–24)

- Python 기반 데이터 로딩, Schema 검사, Snapshot 생성, Manifest·해시 무결성 검증.
- FastAPI의 `GET /health`는 HTTP 응답 가능 여부만 확인합니다. `/docs`는 Swagger UI, `/openapi.json`은 OpenAPI 정의입니다.
- 기존 G3 합성 v1/v2 제공 경로를 보호합니다. R6에서 v1 전용 loader가 v2 Manifest를 거부한 ALIGN-01 연결 문제는 기존 v2 Adapter를 재사용하여 수정했습니다.
- 내부 R6는 `loadHandoff(signal)` → `loadSnapshot(2, trust, signal)`로 신뢰값과 원본 바이트를 확인하고 하나의 검증된 v2 모델을 차트와 선택 탐색에 사용합니다. v1은 별도 기준으로 보존하며 검증 실패 시 자동 대체하거나 이전 값을 정상 결과처럼 표시하지 않습니다.
- RESET FIX1은 공유 초기화 상태만 수정하고 CSP(Content Security Policy) 스크립트 해시를 갱신했습니다. 첫 진입 상태는 기존과 동일하고, Reset은 예산·한국어 메뉴 모두 OFF로 돌아갑니다. Backend, 계약, 데이터 및 디자인은 변경하지 않았습니다.

<a id="stack"></a>

## 09. Technology Stack — 실제 사용 기술과 개발 환경

| 계층 | 기술 및 실제 역할 |
| --- | --- |
| Frontend | HTML5, CSS, Vanilla JavaScript, Three.js r160, 인터랙티브 차트와 도시/월드 렌더링 |
| Backend | Python 3.12, 읽기 전용 로컬 HTTP, 허용 경로·Host·자산 무결성 검증 |
| Data | CSV/JSON, Data Contract v0.4, Schema v2, SHA-256, Web Crypto, 결측 분리 |
| Analytics | Power BI 및 공통 집계 교차 검수; 최종 PBIX 동등성은 별도 확인 |
| Media | HTML5 Video·HTTP Range, 기사 HTML/PDF·뉴스저널 PDF |
| Dev / QA | Git, GitHub, VS Code, Python/pytest, JavaScript/Node.js, Playwright/Chrome |
| Production | Google Cloud Run (asia-northeast3 · 서울), HTTPS |
| 별도 개발 기반 | FastAPI /health 및 합성 G3 시험; 웹 기본 실행의 필수 의존성이 아님 |

[Three.js 라이선스](frontend/THREE-LICENSE.txt) · [Backend 의존성](backend/requirements.txt) · [개발 시험 의존성](backend/requirements-dev.txt).

### 개발 및 QA 기록의 버전 (12.23~24 기준)

| 영역 | 당시 기록 |
| --- | --- |
| OS / 개발 환경 | Windows 11, PowerShell, VS Code |
| Node.js | 24.21.0 |
| Python | 3.12.10 |
| Git | 2.55.0.windows.5 |
| QA | pytest 9.2.0, Playwright Core, Chrome 159.0.8154.112 |
| Backend 의존성 | 과거 requirements Pin: FastAPI 0.168.1, Pydantic 2.14.4, Uvicorn 0.57.0 |

과거 문서의 개발 기록을 이관한 것이며, 신규 설치 또는 운영 runtime 버전을 재확인한 결과가 아닙니다. 실제 설치는 현재 소스의 의존성 파일을 별도로 검토해야 합니다. React·운영 PostgreSQL·AI Agent·운영 CRUD API를 구현 완료 기술로 표시하지 않습니다.

<a id="data-model"></a>

## 10. Data Contract, Pipeline & Logical Data Model — 데이터 연결 규격

```mermaid
flowchart LR
    R["RAW · 관측 원본"] --> C["CLEAN · 자격·제외·AppID"]
    C --> A["ANALYSIS · 집계·분모"]
    A --> V{"Schema / SHA / 값 검증"}
    V -->|통과| S["SERVING · JSON + Adapter"]
    V -->|실패| X["표시 차단"]
    S --> Q["웹·BI·콘텐츠 교차 검수"]
    Q --> P{"사람·공개 승인"}
    P -->|별도 승인 필요| I["내부 검수 범위"]
```

- 원천 상세 데이터 계약: 공통 32열, AppID 문자열, 결측 CSV 빈칸/JSON null, 관측 범위와 단위 보존. 32열은 집계 배열 각각의 스키마와 다릅니다.
- R18: Schema v2, 차트 8종·집계 배열 9개·160행(C01~C08 집계 156행 + 조건 조합 보조 4행). 이는 게임 160개 또는 적격 게임 10,000개를 뜻하지 않습니다.
- 후보군(H-008)·KR55·별도 언어 집단(HF)·DLC 사례·A20 리뷰 집단은 목적과 분모가 다릅니다.
- R18 파일명은 `R18_PUBLIC.json`이지만 내부 검수 플래그는 파일명으로 변경되지 않습니다. 합성 G3 데이터와 실제 R18 검수 집계는 분리하고 실패 시 자동 합성 전환하지 않습니다.
- 현재 가격·언어·리뷰 관측값은 과거 시계열이 아닙니다. 리뷰는 판매량·매출·동시접속·품질을 직접 설명하지 않습니다.

R18 집계 파일명: `frontend/fixtures/R18_PUBLIC.json` (직접 다운로드 링크 제외) · [데이터 어댑터](frontend/compat/public_adapter.mjs) · [데이터 품질 기준](docs/DATA_QUALITY.md). 자료 열람 및 재사용은 권리·공개 승인 범위를 따릅니다.

### Data Map — 데이터 원천별 범위와 연결

| 층위 / 데이터 | 연결 기준 | 분석 / 활용 | 범위 및 제한 |
| --- | --- | --- | --- |
| H-008 출시 후보 | 출시연도·후보 ID | C01, C02 | 136,575 후보 합계, 최종 본편 적격 수 아님 |
| KR55 관측 표본 | AppID, KR/KRW, 관측일 | C03, C05, C08 | 54개 동일 표본, 미확인 분리 |
| HF 출시연도·한국어 | 출시연도, 관측 기준 | C06 | 현재 관측을 과거 지원 시계열로 해석하지 않음 |
| T49 DLC 사례 | 본편·추가 상품·비용 조건 | C04 | 3개 사례 집계, 개별 이용권과 비교 조건 검토 |
| A20 리뷰 | AppID, 동일 리뷰 관측 조건 | C07 | 20개 표본, scatter 17개, 리뷰 0개 3개 분리 |
| R18 집계 전달 | Schema v2, 배열 ID, 관측 기준·버전 | DATA WORLD, CHOICE WORLD | 9개 배열 160행; 본편 160개 아님 |
| R49 기사·뉴스저널·영상 | 근거 ID, 버전, 출처 | NEWS STUDIO / CINEMA / ARCHIVE | 숫자와 출처·AI 표시 교차검수, 자료별 권리 확인 |

R18 기준 KR55와 A20의 공통 AppID는 0개이며 선택 조건에는 리뷰 필터를 적용하지 않았습니다. T49 사례는 2026.12.15 KR/KRW 관측, 1회 비용·선택 확장팩 사례입니다. HF 관측일은 2026.12.15이며 과거 지원 기록이 아닙니다.

Data Contract v0.4는 팀 승인된 전달 기준입니다. v0.25 데이터 인계는 내부 개발 호환성 범위에서 수용됐으며 기사·저널 등 후속 변경분은 담당자의 승인 가능한 최신본을 별도로 인수합니다.

| 관리 층위 | 적용 기준 | 역할 |
| --- | --- | --- |
| Data Contract | v0.4 | 공통 데이터, 집계·단위·정의 및 제공 조건 |
| 공통 데이터 구조 | 32열 | 원천 상세 필드 이름·순서·자료형 기준; 모든 집계 행에 32열을 강제하지 않음 |
| Payload Schema | v1 / v2 | 각 버전의 JSON 구조; v2는 C01~C08 및 보조 배열 규격 |
| Manifest | v1 | Snapshot 버전·참조·SHA-256 및 승인 범위 |
| Publication | `synthetic_dev` / `publication_approved=false` | 내부 개발 프로필; 실제 제공 및 재배포 승인과 별개 |

### Logical ERD — 논리 데이터 모델

아래 ERD는 데이터 계약을 이해하기 위한 **개념적 관계 모델**입니다. 실제 물리 DB의 테이블명이나 실제 서비스 DB 구축을 주장하지 않습니다. 관측 키·자료형·제약은 승인된 원본 데이터 사전 및 개별 관측 조건에 따릅니다.

```mermaid
erDiagram
    GAME_CANDIDATE ||--o{ RELEASE_GENRE : classifies
    GAME_CANDIDATE ||--o{ PRICE_OBSERVATION : has
    GAME_CANDIDATE ||--o{ LANGUAGE_OBSERVATION : has
    GAME_CANDIDATE ||--o{ REVIEW_OBSERVATION : has
    SNAPSHOT ||--o{ CHART_AGGREGATE : supplies
    CHART_AGGREGATE ||--o{ CONTENT_EVIDENCE : supports
    GAME_CANDIDATE {
        string app_id PK
        int release_year
        string qualification_status
    }
    RELEASE_GENRE {
        string app_id FK
        string genre
        float weight
    }
    PRICE_OBSERVATION {
        string app_id FK
        date observed_on
        string region_currency
        decimal observed_price
    }
    LANGUAGE_OBSERVATION {
        string app_id FK
        date observed_on
        string feature
        string support_status
    }
    REVIEW_OBSERVATION {
        string app_id FK
        date observed_on
        string observation_scope
        int review_count
        float positive_ratio
    }
    SNAPSHOT {
        string snapshot_id PK
        string schema_version
        string sha256
        boolean publication_approved
    }
    CHART_AGGREGATE {
        string chart_record_id PK
        string snapshot_id FK
        string metric_id
        string denominator_scope
        string condition
    }
    CONTENT_EVIDENCE {
        string evidence_id PK
        string chart_record_id FK
        string content_version
    }
```

| 데이터 단위 | 연결 기준 | 목적 |
| --- | --- | --- |
| Game / candidate | app_id | 게임 식별 및 본편 자격 |
| Release / genre | app_id, 출시연도·분류 기준 | 출시 후보 및 장르 집계 |
| Price / language / reviews | app_id, 관측일 및 조건 | 경제·언어 접근성 및 평가 |
| Chart / choice | 지표 ID, 기간, 분모, 조건 및 버전 | BI·웹 교차 검수 |
| Manifest / snapshot | 버전 및 payload SHA-256 | 제공 범위, 무결성 |

파일 기반 논리 구조이며 실제 관계형 서비스 DB의 ERD는 아닙니다.

- AppID와 상품 ID는 전달 JSON에서 숫자가 아닌 문자열로 유지합니다. 미확인 CSV 값은 빈칸, JSON은 허용된 위치에서 null로 바꿉니다.
- 후보와 적격 본편, 무료와 0원, 가격과 미확인, 한국어 지원과 미확인은 서로 다른 상태입니다.
- 가격은 확인된 KR/KRW 기준으로 비교하고 정가·관측가·추가비용·구독 주기를 분리합니다.
- 리뷰 긍정률은 0~1 (화면 %), 0 분모는 미산출입니다. 관측 조건과 동일 분모를 유지합니다.
- 장르 복수 분류의 가중 집계, 관측일·버전·출처·이용권 기준을 유지합니다.
- 합성 데이터와 실데이터를 분리합니다. 계약 일치 또는 데이터 형식 PASS가 실제 데이터 자격 및 재배포 허가를 뜻하지 않습니다.

<a id="repository"></a>

## 11. Repository Structure — 저장소 구조

```text
pentagon-project-03/
├── README.md · CHANGELOG.md · AGENTS.md
├── START.cmd · run.py
├── backend/                   # 검증·snapshot·별도 health
├── frontend/
│   ├── kingdom-charts-2.html  # 기본 통합 실행판
│   ├── index.html             # 별도 G3 검수판
│   ├── assets/                # 기사·저널·AI 뉴스 및 웹 자산
│   ├── compat/                # 데이터 어댑터·호환 모듈
│   └── fixtures/              # R18 집계 및 합성 검수 데이터
├── docs/                      # 데이터·팩트체크·QA·시연 자료
├── handoff/heum-r49/          # 인계 검증 코드·설명
├── scripts/                   # 시작·데이터 검증 보조
└── tests/                     # Backend/Frontend 검수
```

### 주요 실행 파일

| 파일 | 역할 |
| --- | --- |
| `run.py` · `START.cmd` | 기본 로컬 실행 / Windows 시작 |
| `backend/kingdom.py` | 통합 HTML 및 관련 무결성 검증 |
| `frontend/kingdom-charts-2.html` | 기본 통합 웹사이트 |
| `frontend/index.html` | 과거 G3 검수 |
| `frontend/compat/connect.mjs` | 데이터 연결 모듈 |
| `frontend/compat/public_adapter.mjs` | 기본 공개 경로용 집계 Adapter; 파일명과 승인 여부 별개 |
| `frontend/fixtures/R18_PUBLIC.json` | R18 집계 검토 데이터 (직접 링크 미제공) |
| `frontend/assets/Article.html` · `Article.pdf` | R49 기사 |
| `frontend/assets/Journal.pdf` | 뉴스저널 |
| `frontend/assets/pentagon-news-final.mp4` | AI 뉴스 영상 |
| `docs/assets/screenshots/` · `docs/assets/demo/` | 기존 README Showcase |
| `docs/assets/manual-review/` | 문서 전용 이미지 보완 범위: 원본 화면 32장 + 주석 화면 6장 + 접속 QR 1장; PR #22 반영, README의 매뉴얼 캡처 32장 로드 확인 |

> 위 저장소 트리는 12.29 소스 통합 기준 핵심 경로만 발췌한 것입니다. 이번 문서 보완은 실행 소스 전체가 아니라 README·사용자 매뉴얼·CHANGELOG 및 표시 자료만 대상으로 합니다. 실제 코드 및 기술 문서는 공식 저장소에서 확인합니다.

<a id="getting-started"></a>

## 12. Getting Started — 설치 및 실행

**기본 실행:** R5 계열 통합 웹사이트 (12.29 main 기준). Python 3.12 환경에서 저장소 루트를 사용합니다. Windows는 `START.cmd` 더블클릭도 가능합니다.

공식 GitHub 저장소: [pentagon-mbc-p3-2026/pentagon-project-03](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03)

새 작업 환경에서만 아래 예시를 사용합니다. 기존 Clone·작업 브랜치에 덮어쓰지 않습니다.

```bash
git clone https://github.com/pentagon-mbc-p3-2026/pentagon-project-03.git
cd pentagon-project-03
git status --short --branch
python --version
python -B run.py
```

| 실행 항목 | 명령 또는 주소 |
| --- | --- |
| 기본 웹 | `python -B run.py` |
| Windows | `START.cmd` |
| 브라우저 자동 시작 해제 | `python -B run.py --no-browser` |
| 기본 주소 | http://127.0.0.1:8080/ |
| 대체 주소 | http://127.0.0.1:8081/ |
| 종료 | Ctrl+C |
| 개발자용 이전 합성 G3 검수 | `python -B run.py --g3` (실데이터판과 별개) |

터미널에 출력된 실제 주소를 사용합니다. HTML을 직접 열지 말고 로컬 HTTP 서버로 실행하세요. 기본 실행에는 별도 운영 DB/외부 API 키/FastAPI 서버가 필요하지 않습니다. 승인된 자산 및 해시 검증을 통과해야 하며 기존 HTML·CSP·해시를 임의로 수정하지 않습니다. 기본 통합판과 별도 시험 모드의 결과를 구분합니다.

### Read-only HTTP — 데이터·콘텐츠 제공 경로

| 로컬 GET/HEAD 경로 | 제공 내용 |
| --- | --- |
| `/` | 통합 HTML |
| `/compat/public_adapter.mjs` | 데이터 어댑터 |
| `/compat/data/R18_PUBLIC.json` | R18 JSON |
| `/assets/Article.html` · `/assets/Article.pdf` | 기사 |
| `/assets/Journal.pdf` | 뉴스저널 |
| `/assets/pentagon-news-final.mp4` | AI 뉴스 MP4 (GET Range 지원) |

로컬 서버는 허용되지 않은 Host 403, 등록되지 않은 경로 404, 부적합 Range 416을 반환하는 읽기 전용 구조입니다. 운영 Cloud Run의 서버 구현·모든 오류 응답이 로컬과 동일하다고 가정하지 않습니다. `backend/main.py`의 GET /health는 별도 개발 기반입니다.

### 별도 Backend Health Foundation (조건부)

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

### 별도 시험 재현 — 공개 Health 범위와 내부 검증 분리

**공개 등록 범위의 Health 테스트:** 12.24 역사적 Backend 8개 범위에는 tests/test_health.py와 두 requirements 파일이 포함됩니다. 승인 develop에 해당 파일이 통합됐으며, 실제 파일과 승인된 설치 환경을 확보한 후에만 다음 절차를 사용합니다. 현재 원격 Clone의 실행 보장을 뜻하지 않습니다.

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend/requirements-dev.txt
.\.venv\Scripts\python.exe -B -m pytest -p no:cacheprovider tests/test_health.py -q
```

Health 실행에는 backend/__init__.py, backend/main.py, backend/requirements.txt가 필요하고, Health 테스트에는 pytest와 FastAPI TestClient의 httpx 등 개발 의존성이 추가로 필요합니다. /health, 읽기 전용 메서드, Swagger HTML 및 OpenAPI 계약을 확인하는 범위이며 데이터 제공·R6 통합 검증은 아닙니다.

12.24 당시 내부 데이터 시험은 공개 최소 8개 묶음과 구분했습니다. 최신 main의 전체 의존성 및 테스트를 이번 README 작업에서 새로 실행하지 않았으므로 전체 pytest 통과를 약속하지 않습니다. Health 검증은 데이터 제공·UI 통합·권리 검증이 아닙니다.

<a id="testing"></a>

## 13. Testing & Validation — 시험 결과와 범위

12.29 소스 기준: [main 97677b5](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/tree/97677b588996728319364a804c90401414f5aca9) · [PR #20](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/20).

| 검증 구분 | 결과·범위 |
| --- | --- |
| 소스 보존 | main Tree `1e3ee61ca41d0a1ddfa279326e8f842bb51df740`; 산출물 소스 ZIP 94/94 Git blob 바이트 일치 |
| 산출물 ZIP | v0.2 원본 ZIP 32개 파일, manifest 31/31 일치(파일 무결성) |
| 운영 접속 | Cloud Run GET / 200, 운영 HTML SHA-256 `124ce575aac8b342090793daad8c7b654bbcbe0746099fa4b56ded519d9cfb64` |
| 운영 자산 | 12.29 기록: JSON·어댑터·기사 HTML/PDF·저널 PDF 5/5 바이트 일치; MP4 Range 206(64바이트 일치), 미등록 경로 404 |
| main / 운영 HTML | 서로 다른 SHA. CSP script hash·Cloud Run Origin 허용 변경 2건으로 기존 관측 응답 재현 PASS. Cloud Run revision/image digest·빌드 출처 전체 일치와 동일한 의미가 아님. |
| 이전 로컬 통합 QA | R5-04 Frontend 75/75, Backend 198/198; R49 Backend 137/137, HTTP 50/50, R49 로컬 PC 8/8; R25 PC·모바일 에뮬레이션 각각 9/9; R5-07 Backend 96/96, 최종 로컬 HTTP 53/53. 기존 단계별 기록이며 중복 합산하지 않음. |
| 최신 UI 관측 | 매뉴얼 v1.2: 3개 상세 차원·강조 카드, 4개 필터 조합, 뉴스 영상 3개 안내창과 초기 재생, DATA LAB 검증 창, Chrome 390×844 메뉴·필터·복귀 확인. |
| 전체 QA | PARTIAL: 최신 실기기·전체 브라우저·장시간 성능·전체 MP4/PDF·접근성은 별도 확인. |

### 12.21–24 역사적 QA (합성·R6 기준)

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

위 결과는 2026-12-23~24 당시 Backend, Web Adapter 및 RESET FIX1의 검증 이력입니다. 12.28 R5-07 기술 검증 기록은 아래 표에서 확인합니다. 각 단계의 검증 결과는 중복 합산하지 않습니다.

### Defect & Fix

| 결함 | 수정 및 상태 |
| --- | --- |
| 기존 G3 DEFECT-01/02 | C08 조건 공유·C05 CSP 해결 후 기존 R2 PASS 유지 |
| ALIGN-01 | v1 전용 검증기로 인해 v2 Manifest가 거부된 문제, 기존 v2 Adapter를 재사용하여 연결 수정 |
| ALIGN-01-RESET-01 | 초기화에서 두 조건이 ON으로 남는 문제; OFF(00)로 수정, FIX1 독립 54/54 PASS 후 BASECAMP 공식 종결 |
| CIN-ESC-01 | 안내창 Escape·포커스·도시 복귀 결함 관련 기존 종결 유지; FIX1에서 재시험하지 않음 |

초기 FAIL 기록은 삭제하지 않고 수정 및 재시험 결과와 별도로 보존합니다. C08과 CHOICE의 Reset은 합성 선택 모델 12개 전체(조건 00)로 복원되며, 첫 진입 기본 상태 11은 그대로 유지합니다. 합성 조건 조합 00/10/01/11 및 양방향 상태 공유가 집중 재시험에서 확인됐습니다.

RESET FIX1 독립 시험은 Windows/Chrome 159, 1440×900 Reduced Motion, 별도 루프백 서버의 집중 검증입니다. 해당 실행에서 Console 오류·CSP 위반·외부 요청은 0건입니다. 수정에 영향받지 않는 기존 검증 기록은 변경 범위에 근거해 보존합니다. 이 결과를 전체 R6 100% PASS, 물리 모바일 시험, 보안 전수 시험 또는 실데이터 운영 검증으로 확대하지 않습니다.

### 12.28 R5 최종 로컬 기술 검증 (기존 기록)

| 검증 항목 | 결과 |
| --- | --- |
| R5-04 Frontend | 75/75 PASS |
| R5-04 Backend | 198/198 PASS |
| 최종 영상 Backend | 116/116 PASS |
| 영상 HTTP | 37/37 PASS |
| 모바일 Backend | 58/58 PASS |
| R49 Backend | 137/137 PASS |
| R49 HTTP | 50/50 PASS |
| R49 로컬 PC 독립 QA | 8/8 PASS |
| R25 PC 조건 검증 | 9/9 PASS |
| R25 모바일 에뮬레이션 | 9/9 PASS |
| HTTPS 허용 주소 | 4/4 PASS |
| HTTPS 차단 주소 | 12/12 PASS |
| 프로젝트 경로 해석 | 28/28 PASS |
| R5-07 최종 Backend | 96/96 PASS |
| 최종 로컬 HTTP | 53/53 PASS |

각 검증 결과는 해당 개발 단계와 기준본에 귀속하며 중복 합산하지 않습니다.

#### 모바일 사용성 개선

- MOB-R5-01 CLOSED — DATA LAB 기능 버튼 겹침 해결.
- MOB-R5-02 CLOSED — 뉴스저널 PDF 열람 및 다운로드 버튼 겹침 해결.
- 320px, 375px, 390px, 430px, 768px 및 PC 검증.
- 대상 버튼 겹침 면적 0px² 확인.
- 모바일 Safe Area 및 최소 터치 영역 44px 적용.

기사 PDF 2페이지·저널 PDF 12페이지 및 영상 재생/음향/자막/탐색/전체화면은 12.28 당시 검증 이력입니다. 12.29 신규 전체 실기기·운영 콘텐츠 전수 검증으로 확대하지 않습니다. 이 통합 README 생성 시 신규 실행 시험은 하지 않았습니다.

<a id="workflow"></a>

## 14. GitHub Workflow & Deployment — 협업 및 배포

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

### 12.24 역사적 GitHub 기준선 및 최초 통합 허용 범위

주요 경로만 표시했으며 일부 .gitkeep은 생략했습니다. 2026-12-24 승인 기준 main은 `2c770020b42f07c603e9ed98f7c6340e183c7262`, develop은 `022e7ceff841f6c1b6217a960cde8b40022673d3`입니다. 두 Branch의 공통 Tree는 `258c4f96416f1f5ddd41205bc41bfb42e2a7e7d0`이며 등록 파일 39개, 승인 기술 소스 무결성 13/13(Backend 8개·Frontend 5개)입니다. PR #10 문서 통합 및 PR #11 main 소스 통합은 MERGED / Main Source Integration COMPLETE입니다. 12/23의 develop 선행 Commit 수와 통합 대기 상태는 당시 기준의 역사 기록입니다.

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

### 배포 기준일 · 2026.12.29

| 항목 | 관측 및 상태 |
| --- | --- |
| 배포용 소스 Main (PR #20, 당시 기준) | `97677b588996728319364a804c90401414f5aca9` |
| 문서 반영 Main (PR #21, 보완안 작성 기준) | `7c5e21afa368866205e68ee495865713aa689830` |
| PR #20 당시 main Tree | `1e3ee61ca41d0a1ddfa279326e8f842bb51df740` |
| 원격 develop | `5394eb3868a083dc8b874eb7634e081180964c78` |
| develop Tree | `9899d79baa735ea606bd8c6f5c511326f290d918` |
| 소스 통합 PR / 문서 PR | [PR #20](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/20) / [PR #21](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/21) (MERGED) |
| 운영 주소 | [Cloud Run · HTTPS](https://pentagon-project-03-526679508535.asia-northeast3.run.app/) |
| 운영 HTML | GET / 200; 소스 HTML과 SHA가 다름, 확인된 두 구성 차이와 이미지 digest 검증 범위 별도 |
| GitHub Pages | 12.28 호환 및 준비 대상, 현재 Production URL은 Cloud Run으로 확인 |

12.28 기존 기록에는 팀장의 GitHub 통합·외부 배포 진행 승인 확보가 기재되어 있습니다. 해당 승인이 모든 개별 데이터·미디어의 재배포 권리를 보장하지는 않습니다. 배포 기록은 Commit, 데이터 버전, URL, revision·image digest, 롤백 대상, QA, 승인과 함께 관리합니다. PR #21은 김형석이 문서 전용 브랜치에서 직접 Commit·Push·PR 생성·병합한 기록이며, PR #20 대비 변경 파일은 README와 매뉴얼 MD 두 개뿐입니다. GitHub에 등록된 별도 리뷰 기록은 확인되지 않았으며 오프라인 리뷰·승인 여부는 별도 기록으로 확인해야 합니다. 이후 PR #22에서 문서 이미지 참조를 보완했습니다. 후속 변경은 팀 검토·승인 후 문서 전용 PR로 진행합니다.

<a id="rights"></a>

## 15. Data Sources, Rights & Security — 출처·권리·보안

Steam 관련 수집·관측 자료의 출처, 수집일, 관측 조건, 기준 연도, 제외 사유, 이용 조건, 방법 및 한계를 데이터 관리 기준으로 기록합니다. 최종 승인된 실제 데이터의 세부 인용 정보는 검수 이후 추가합니다.

- 승인된 코드와 문서·테스트 코드·공개 적격 경량 자료만 GitHub 등록 대상으로 검토합니다. 미승인 이미지·실데이터·합성 Fixture·QA ZIP·PBIX·뉴스 미디어·내부 저장 링크 또는 내부 원본을 공개하지 않습니다.
- API Key, Token, 실제 `.env`, 비밀번호 및 인증정보, 개인정보를 Git과 공개 PR/Issue에 기록하지 않습니다. `.env.example`은 비밀 없는 예시로만 관리합니다.
- `.gitignore`는 추적 방지를 돕는 수단이며 기존 Git 이력을 삭제하지 않습니다. Stage 전 권한과 내용 검토가 필수입니다.
- 코드 라이선스와 외부 데이터·콘텐츠 이용권이 확인되기 전 임의로 MIT 등 라이선스를 부여하거나 제3자의 사용 권리를 보장하지 않습니다.
- 오류·보안 문제나 의도하지 않은 공개 가능성을 발견하면 추가 공개를 중단하고 승인된 내부 채널에 보고합니다.

관련 문서: [SECURITY.md](SECURITY.md), [DATA_QUALITY.md](docs/DATA_QUALITY.md), [FACT_CHECK.md](docs/FACT_CHECK.md), [QA_GUIDE.md](docs/QA_GUIDE.md), [QA_REPORT.md](docs/QA_REPORT.md). 이 DATA/QA 문서 4개는 승인 main/develop 기준에 실제 존재하므로 저장소 상대 링크로 연결했습니다. 문서 존재 및 main 소스 통합은 전체 QA 완료나 공개 실행판·운영 배포 승인을 뜻하지 않습니다.

- R18 집계 및 개별 자료는 파일명 "PUBLIC"과 무관하게 `publication_approved=false`입니다. 본문은 원천 자료 직접 다운로드 링크를 추가하지 않습니다.
- 12.29 개발 담당자가 신규 매뉴얼 캡처 32장 및 README 수록 자료의 외부 공개 승인을 확보했다고 보고했습니다. 이 보고를 README 표시 범위에 반영합니다. 승인 원문·세부 권리조건은 별도 팀 기록으로 관리하며, R18 원천 데이터와 외부 자료의 독립적인 재사용·재배포 권리를 일괄 보장하지 않습니다. 기존 공개 Showcase 및 영상의 게시 상태도 저작권 허가 자체를 의미하지 않습니다.
- Steam 관련 자료의 구체적 출처·수집 기준·관측일·이용 조건은 데이터 담당자의 최종 승인 근거를 따릅니다. 미확인 값을 0이나 미지원으로 대체하지 않습니다.

<a id="technical-docs"></a>

## 16. Deliverables & Technical Documentation — 산출물 및 기술 문서

프로젝트 산출물은 5단계 15종 일반 안내, 내부 17종 관리 목록 및 기관 제출 7묶음으로 구분합니다. 아래는 통합 산출물 문서 v0.4와 원본 검토 패키지 v0.2에서 추출한 공개 README용 목차입니다. 원본 내부 링크·미승인 ZIP·PBIX·원천 데이터는 이 README에 직접 연결하지 않습니다.

| 기관 제출 묶음 | 산출물 | 확인 및 남은 검수 |
| --- | --- | --- |
| 기획 | 기획서 · 요구사항 정의 · WBS · 작업일지 | 승인된 팀 기획·일정과 대조 |
| 데이터 | CSV/JSON · 데이터 사전 · 논리 ERD · 검수용 SQL | 32열 계약 · R18 160집계 행; 적격 원천/권리 확인 별도 |
| 시각화 | Power BI · C01~C08 · 차트별 집계 및 필터 | 최종 PBIX·새로고침·필터/수치 동등성 확인 |
| 웹·기사 | 인터랙티브 웹 · 화면 설계 · 아키텍처 · HTTP/API 명세 · 기사 | Cloud Run 접속 · HTML/PDF 제공 기록; 최종 수치/권리/운영 QA 별개 |
| AI 뉴스 | 약 1분 MP4 · 대본 · 장면표 · AI 표시 · 제작 근거 | 기존 영상 자산 인계, 전체 운영 재생·최종 제작 근거 확인 |
| 뉴스저널 | 인포그래픽 PDF 1권 · 출처·팩트체크 | 12쪽 PDF 인계; 최종 승인 별도 |
| 발표·코드 | GitHub·실행 코드·README·QA·변경 이력·사용자 매뉴얼·시연 영상·PPT·결과보고서 | 94개 소스 파일 검증 기록, 최종 5~10분·100MB 이하 시연 실물 및 팀장 제출 승인 별개 |

**DB 설계:** 산출물의 ERD/SQLite DDL은 집계 JSON을 설명·검수하기 위한 논리 모델과 검수용 스크립트입니다. 운영 관계형 데이터베이스가 구현된 것으로 설명하지 않습니다.

### 저장소에서 확인할 문서

| 기술 문서 | 내용 |
| --- | --- |
| [CHANGELOG.md](CHANGELOG.md) | 실제 변경 범위와 검증·승인 이력 |
| [AGENTS.md](AGENTS.md) · [CONTRIBUTING.md](CONTRIBUTING.md) | 개발 규칙·브랜치·PR·리뷰 |
| [SECURITY.md](SECURITY.md) | 보안 및 자료 보호 |
| [DATA_QUALITY.md](docs/DATA_QUALITY.md) | 데이터 검수 기준 |
| [FACT_CHECK.md](docs/FACT_CHECK.md) | 수치·근거 검토 |
| [QA_GUIDE.md](docs/QA_GUIDE.md) · [QA_REPORT.md](docs/QA_REPORT.md) | 검증 재현 및 결과 |
| [R49 인계 문서](handoff/heum-r49/README.md) | 기사·저널 관련 인계 |
| [사용자 매뉴얼 요약](#user-manual) · [전체 사용자 매뉴얼 MD](PENTAGON_WEBSITE_USER_MANUAL_20261229_v1.2_FINAL_REVIEW.md) | 웹 조작·필터·차트·모바일 및 문제 해결 |

### 제출 패키지 실물 및 범위 확인

| 검토 항목 | 확인 내용 |
| --- | --- |
| 최종 산출물 ZIP v0.2 | 32개 파일, ZIP CRC 통과, manifest 31/31 일치 |
| 소스 ZIP | 94/94 Git blob 바이트 일치 (12.29 PR #20 당시 Main 기준) |
| 산출물 관리 v0.4 | 17개 유형, 7개 제출 묶음 매핑 |
| 사용자 매뉴얼 v1.2 | 12.29 화면 기록과 단계별 사용법을 본 문서 06~07절에 통합 |
| 개발·검수 기록 | 12.21~24 합성/R6 및 12.28 R5, 12.29 접근 확인의 범위 구분 |
| 미확정 | 최종 유효 데이터 10,000행, 최신 PBIX 전수 대조, 개별 자료 이용권, 제출·발표 완료 여부 |

제출용 소스와 원본 대용량 자료(데이터·PBIX·미디어 등)는 팀 승인 경로에서 별도 관리합니다. 본 통합 README ZIP은 원본 제출 패키지를 대체하지 않습니다.

<a id="status"></a>

## 17. Current Status & Limitations — 현재 상태 및 한계

**2026.12.30 문서 검증** · PR #22 병합본(`c16a7a8`)에서 GitHub README 이미지 42개가 모두 표시됐습니다. 고유 파일은 41개이며 도시 화면을 두 번 사용했습니다. 내부 링크 84개의 이동 대상도 확인했습니다. 아래 표는 PR #21 당시의 기록입니다. 전체 서비스 QA는 별도로 진행합니다.

| 영역 | 12.29 기준 상태 | 범위 |
| --- | --- | --- |
| G1 개발 기준 | APPROVED (기존) | 역사적 승인 |
| G2 Data Contract v0.4 | 팀 승인 (기존) | 데이터 자격·이용권과 구분 |
| G3 합성 검증 | PASS (기존) | 합성 v1/v2 및 R6 별도 범위 |
| R18 실제 집계 연동 | 기술 연결 확인 / REVIEW REQUIRED | 자료 자체의 공개, 최종 적격 수 승인 아님 |
| BI·웹·콘텐츠 동등성 | 추가 검토 필요 | 최종 PBIX·기사·영상 수치 전수 검증 |
| GitHub main | PR #21 MERGED (12.29) | PR #20 대비 문서 2개 변경, 실행 코드 변경 없음 |
| 운영 HTTPS | HTTP GET 200 확인 | 전체 장시간 운영·revision / digest 검증 아님 |
| 전체 QA | PARTIAL | 단계별 PASS 외의 미검증 항목 보존 |
| README 신규 표시 자료 외부 공개 | 승인 확보 보고 (12.29) | 신규 캡처 32장 및 README 수록 승인 범위 |
| GitHub README 반영 / 실제 렌더링 | PR #21 MERGED / PARTIAL | 화면상 일부 Markdown·Mermaid 정상, 기존 Showcase 9개 자산 존재 확인, 신규 캡처 경로 누락 404; 이미지·링크 전체 검수는 후속 PR |
| R18 원천 자료 외부 공개 | 자료별 별도 승인 필요 | R18 publication_approved=false 유지 |
| 최종 발표·제출 | 별도 확인 | 일정과 제출 완료를 혼동하지 않음 |

**알려진 제한 및 승인 경계**

- R18 `scope=team_internal_review`, `runtime_ready=false`, `publication_approved=false`, `contract_status=REVIEW_REQUIRED_REAL_DATA_ADAPTER` 유지. 기사·저널의 기존 검토 문구 및 자료 권리 확인이 필요합니다.
- 유효 원천 10,000행 및 최종 본편 자격, 분석·BI·기사·저널 동일 표본/분모, C04·C07 자료 이용권 및 지역 대체 필터 승인 미확정.
- CHOICE WORLD 3개 상세 차원의 ‘합성 예시’ 문구 불일치, 기사 iframe 내부 인쇄 제한, 좁은 화면에서 상단 버튼 표시 상태는 별도 검토.
- Cloud Run 운영 URL 접속 가능 여부와 배포 재현성·권리·실기기 QA·강사/팀장 최종 승인 및 제출은 별도의 상태입니다.

[QA 보고서](docs/QA_REPORT.md) · [QA 실행 가이드](docs/QA_GUIDE.md) · [팩트체크](docs/FACT_CHECK.md) · [변경 이력](CHANGELOG.md). 상세 단계별 시험 이력은 기존 기록을 보존합니다.

추가 확인: 실제 iPhone/Android, Safari/Firefox, 장시간 성능, 음향 및 접근성, 최신 전체 기사·MP4·PDF 다운로드와 인쇄, 지역 필터 또는 강사 승인 대체 기준, 누락 후 재진입 차단. 12.28의 실제 Production HTTPS 미시험 기록은 당시 상태입니다. 12.29 HTTP 관측으로 전체 QA가 PASS로 바뀌지는 않습니다.

<a id="history"></a>

## 18. Development History & Final Delivery — 개발 이력 및 인계

| 날짜 | 단계 및 이력 |
| --- | --- |
| 12.14–15 | 기획, 요구사항, 개발 규칙·계약 검토 |
| 12.16–17 | 초기 ZIP·데이터·정적 웹 구조 비교, 설계 |
| 12.18–21 | Backend Foundation, 합성 v1/v2, G3 기술 검증 |
| 12.21–23 | v2 Adapter, ALIGN-01, RESET FIX1, 독립 검수 |
| 12.24 | 예비발표용 R6 합성 시연판; 승인 소스 13/13·등록 39개 비교 이력; PR #6/#8/#9/#10/#11 소스 통합. 당시 전체 QA PARTIAL 및 Production HOLD |
| 12.25–28 | 실제 집계·R49 기사·AI 영상·저널, R5 모바일·보안·HTTPS 경로 호환; 로컬 기술 검수 |
| 12.29 | PR #20 main 기준 소스, 산출물 무결성, Cloud Run HTTPS 응답 및 사용자 매뉴얼 화면 기록 |
| 12.29 | README v1.2: 신규 캡처 및 README 수록 자료의 외부 공개 승인 확보 보고 반영; 배포 주소 상단 명시 |
| 12.29 | 문서 PR #21 Main 병합; 변경 파일 2개, 이미지 누락 확인; PR #21 병합 SHA `7c5e21afa368866205e68ee495865713aa689830` |
| 12.29 이후 | 공통 이미지 폴더 보완 후 Markdown·Mermaid 및 링크 재검수; 원천 자료별 최종 공개 승인·발표/제출 근거 및 전체 운영 QA |

12.24 당시 G4 실제 데이터·G5 BI는 HOLD였고 Public Edition 및 Production은 BLOCKED/HOLD 상태였습니다. 이후 기술 구현 및 실제 HTTPS 응답 확인은 시점이 다른 기록이며, 과거 승인 상태를 소급 변경하지 않습니다.

### 인계 체크리스트

- [x] README 통합 및 신규 화면 32장·수록 자료 외부 공개 승인 확보 보고 반영.
- [x] 운영 배포 주소를 README 상단·사용자 매뉴얼·배포 정보에 명시.
- [x] PR #21 Main 병합 및 PR #20 대비 문서 2개 변경 확인. 기존 작업 브랜치와 나머지 커밋은 백업에 보존.
- [ ] 후속 PR 시점의 Main SHA·변경 파일 Allowlist 및 팀원 리뷰·승인 재확인.
- [x] PR #22 병합 후 README 이미지 42개(고유 파일 41개)와 내부 링크 84개의 대상 확인.
- [ ] 별도 매뉴얼의 주석 이미지·QR 공개 범위, Mermaid 표시와 시연 영상 재생 확인. 작성자 외 팀원 검토와 승인 전 Merge 금지.
- [ ] 데이터 최종 적격 수, 실제 이용권, BI·웹·기사·영상 수치 및 분모, 실기기·운영 검증 기록 보완.
- [ ] 실제 발표·최종 제출 여부, 승인된 릴리스 Commit·배포 revision·롤백 기준을 인계 자료에 기록.

PR #21의 이미지 누락은 PR #22에서 보완했습니다. 별도 매뉴얼과 Mermaid 전체 표시 검증은 남아 있습니다. 사람의 판단·검수·승인을 AI로 대체하지 않습니다.

**TEAM PENTAGON — Evidence before conclusions.**  
**BUILD. VERIFY. DEMONSTRATE. DELIVER.**
