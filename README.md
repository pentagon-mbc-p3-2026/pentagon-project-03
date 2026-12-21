# TEAM PENTAGON

**MBC AI Data Journalism Project 03 · Steam Data Analytics & Interactive News Platform**

> **게임은 많아졌는데, 우리의 선택권도 넓어졌을까?**  
> Steam 데이터로 살펴보는 게임 시장 변화와 한국 소비자의 선택 환경.

| Project | Updated | Development | Publication |
| --- | --- | --- | --- |
| Data Journalism | 2026-12-21 (KST) | Local synthetic validation reported | Approval pending |

## Project Overview

TEAM PENTAGON은 게임 시장의 공급 변화, 가격 접근성, 한국어 지원과 이용자 평가를 데이터로 분석하는 인터랙티브 데이터 저널리즘 프로젝트입니다.

검증된 근거를 시각화, 기사, AI 뉴스 영상, 뉴스저널로 연결하여 한국 소비자의 선택 환경을 살펴봅니다. 게임 추천·순위 사이트가 아니며, 결론을 사전에 정하지 않습니다.

- **분석 범위:** 2017–2026년 Steam 출시 데이터. 2026년은 부분 연도이므로 완전 연도와 구분합니다.
- **모집단:** 정식 출시 유·무료 본편을 대상으로 하며 DLC, 체험판, 테스트, 합본, 앞서 해보기 등은 별도 검토합니다. 전체 적격 모집단은 아직 확정되지 않았습니다.
- **핵심 가치:** 재현 가능한 분석, 데이터 근거, 독자 이해, 공익성, 사람의 검수.

## Research Questions

| 관점 | 핵심 질문 |
| --- | --- |
| Supply | 게임 공급은 얼마나 다양해졌으며 어떤 장르와 출시 특성이 나타나는가? |
| Price | 검증된 한국 지역 원화 가격과 추가 비용은 선택에 어떤 제약을 주는가? |
| Language | 한국어 메뉴·자막·음성 지원 여부는 선택 환경을 어떻게 바꾸는가? |
| Reviews | 동일 조건의 이용자 평가에서 어떤 차이가 관찰되는가? |
| Choice | 여러 조건을 함께 고려하면 소비자에게 가능한 선택 범위는 어떻게 달라지는가? |

현재 가격·언어·리뷰 관측값을 과거 시계열로 해석하지 않습니다. 리뷰는 판매량·매출·동시접속자 수나 품질을 직접 뜻하지 않으며, 상관관계와 인과관계를 구분합니다.

## Team & Responsibilities

| 역할 | 책임 |
| --- | --- |
| Team Lead / Data | 연구 범위 조율, 수집·정제, 공통 데이터셋, 데이터 사전 |
| Analytics | 분석 기법, 통계, Power BI, 차트 및 수치 검증 |
| Development | 웹 아키텍처, UI/UX, Frontend, Backend, GitHub, 통합 |
| News Content (2 members) | AI 뉴스 영상 공동 제작, 기사·뉴스저널 제작 및 콘텐츠 검수 협업 |
| All Members | 교차 검수, 결과 확인, 발표 |

강사는 교육 과정의 지도 및 검수 역할을 수행합니다. 개인 정보는 공개 범위 확인 후에만 포함합니다.

## User Experience

**ACTUAL — 로컬 합성 데이터 검증 보고 / PLANNED — 최종 사용자 경험**

목표 화면 흐름: Digital Rain 인트로(스킵·모션 감소 옵션) → Cyberpunk City 허브 → DATA WORLD → 인터랙티브 차트 → 허브 복귀. 로컬 합성 데이터 연동 및 첫 화면 흐름의 시험 결과가 보고되었으며, 전체 목표 화면의 완성·공개를 의미하지 않습니다.

최종 목표는 도시형 탐색 화면을 통해 공급, 가격, 언어, 평가, 선택의 5개 분석 장과 기사·영상·뉴스저널·근거 및 방법을 연결하는 것입니다. 5개 분석 장과 서로 다른 8종 이상의 차트라는 요구사항은 별개입니다.

독자가 차트 값, 단위, 분모, 기간, 출처와 한계를 확인할 수 있도록 하고, 키보드 탐색·모바일 레이아웃·읽기 가능한 데이터 대안을 검수합니다. 최종 실데이터 UI 및 접근성 종합 시험은 별도 검증 대상입니다.

## System Architecture

**Static-first Hybrid Architecture** — 2026-12-21 개발 방향으로 채택. 아래는 목표 구조이며, 모든 구성 요소의 통합 구현이 완료되었다는 뜻이 아닙니다.

```mermaid
flowchart TD
    A["Data / source outside Git"] --> B["Python / Pandas"]
    B --> C["Validation + SHA-256"]
    C --> D["Versioned CSV / static JSON"]
    D --> E["Power BI"]
    D --> F["Frontend<br/>HTML / CSS / JavaScript"]
    E --> G["Cross-check & editorial QA"]
    F --> G
    D -.-> H["FastAPI foundation<br/>Future optional read-only API"]
    H -.-> F
    G --> I["Approved news / web / journal"]
```

- 승인된 검증 정적 JSON을 동일 출처(same-origin)에서 읽는 방식을 우선합니다.
- Backend는 데이터 로딩, 스키마·해시 검증, 버전 고정 산출물 생성을 담당합니다.
- 기존 FastAPI Foundation은 유지하되 Frontend의 필수 런타임 의존성으로 삼지 않습니다.
- 새로운 API·서비스 DB는 기능적 필요성과 승인을 확인한 뒤 도입합니다.
- 로컬 구현은 합성 데이터로 먼저 검증하며, 실데이터 제공·공개·배포는 별도 승인을 받습니다.
- 현재 승인된 전달 규격은 payload 스키마 v1입니다. v2 데이터 후보는 기술 검증 보고가 있으나 계약 변경안과 실제 FE/BE 호환성 검증이 남아 있습니다. 실패 시 제공을 차단하며 이전 Snapshot으로 자동 대체하지 않습니다.

## Technology Stack

| 영역 | 기술 방향 | 상태 |
| --- | --- | --- |
| Frontend | HTML, CSS, Vanilla JavaScript, 로컬 차트 렌더링 | ACTUAL — 로컬 합성 데이터 연동 및 QA 보고; 후속 화면 구현 진행 |
| Backend | Python, 기존 FastAPI Foundation | ACTUAL — 로컬 합성 Snapshot 생성·검증 보고; 실데이터 제공 HOLD |
| Data | Python, Pandas, 검증된 Static JSON, CSV, SHA-256 | PARTIAL — v2 후보 기술 검증 보고; 계약 및 실제 제공 승인 대기 |
| Analytics | Power BI, 공통 집계 기준 | ACTUAL — 분석 구조 인계 보고 / 최종 교차 검증 대기 |
| Collaboration | Git, GitHub, 업무별 브랜치, PR | ACTUAL |
| Database | 별도 서비스 DB | HOLD |
| New API / AI Agents | 필요성 검증 후 설계 | HOLD |
| Deployment | 정적 호스팅 우선 검토, 서버형 서비스 대안 | PLANNED — 승인 대기 |

새로운 프레임워크, 외부 서비스, 유료 기능 및 의존성은 별도 승인 후 추가합니다.

## Repository Structure

**ACTUAL — 원격 `develop`의 2026-12-21 조회 기준**입니다. 향후 병합된 브랜치의 구조는 검수 후 갱신합니다.

```text
pentagon-project-03/
├── .github/
│   ├── pull_request_template.md
│   └── workflows/          # .gitkeep
├── analysis/               # .gitkeep
├── backend/                # .gitkeep
├── content/                # .gitkeep
├── database/               # .gitkeep
├── docs/                   # .gitkeep
├── frontend/               # .gitkeep
├── scripts/                # .gitkeep
├── tests/                  # .gitkeep
├── .env.example
├── .gitattributes
├── .gitignore
├── AGENTS.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── README.md
└── SECURITY.md
```

| 폴더 | 용도 |
| --- | --- |
| `frontend/` | 웹 UI, 탐색, 차트, 필터 |
| `backend/` | 데이터 검증·제공, 기존 FastAPI Foundation |
| `analysis/` | 분석·사전 집계 코드 |
| `database/` | 필요성 승인 후 DB 스키마·관련 코드 (현재 HOLD) |
| `content/` | 공개 승인된 기사 및 경량 콘텐츠 |
| `scripts/` | 검증·보조 작업 도구 |
| `tests/` | 단위·회귀·통합 확인 코드 |
| `docs/` | 공개 가능한 기술 문서 |
| `.github/workflows/` | 향후 승인된 자동화 (현재 자리표시자) |

원격 `develop`에는 위 앱·분석 폴더의 실행 가능한 소스가 등록되어 있지 않습니다. 기존 로컬 Steam·Frontend·Backend 작업은 독립 Worktree에서 보호하며, 검증과 승인 단계를 거쳐서만 공유 저장소로 반영합니다. 원본 자료와 대용량 산출물은 저장소 밖의 승인된 보관 위치에서 관리합니다.

## Data Pipeline

```mermaid
flowchart TD
    A["RAW<br/>Source & provenance"] --> B["CLEAN<br/>Eligibility & normalization"]
    B --> C["ANALYSIS<br/>Reviewed aggregation"]
    C --> D{"Validation passed?"}
    D -->|Yes| E["SERVING<br/>Versioned snapshot + manifest"]
    D -->|No| F["Block output<br/>Report issue"]
    E --> G["Charts & content cross-check"]
    G --> H{"Human approval?"}
    H -->|Yes| I["Eligible for release review"]
    H -->|No| J["Internal review only"]
```

공통 데이터셋·데이터 사전·분석표는 각 업무 영역의 SSOT(Single Source of Truth)로 관리합니다. 출처·관측일·버전·이용권·자격 기준·결측 및 제외 사유를 기록합니다.

- AppID는 문자열로 보존하며 후보와 정식 출시 본편을 구분합니다.
- 가격 비교는 확인된 한국 지역 원화 관측값을 기준으로 합니다. 0원과 가격 미확인, 무료 여부의 true/false/null을 구분합니다.
- 한국어 메뉴·자막·음성의 지원/미지원/미확인을 구분합니다.
- 리뷰는 동일 관측 조건·분모에서만 비교하며 0분모 비율은 미산출합니다.
- 합성 Fixture와 팀 내부 실데이터를 분리합니다. 검증 실패 또는 승인 누락 시 제공·공개 경로를 차단합니다.

최종 유효 데이터 10,000행 이상은 검증 목표이며, 현재 달성했다고 주장하지 않습니다.

## Development Workflow

```mermaid
flowchart TD
    A["Check develop + scope approval"] --> B["Independent task branch"]
    B --> C["Implement + test + changelog"]
    C --> D{"Each Git step approved?"}
    D -->|No| C
    D -->|Yes| E["Approved commit / push / PR"]
    E --> F["Peer review + human approval"]
    F --> G["Merge to develop"]
    G --> H["Integration QA"]
    H --> I["PR to main"]
    I --> J["Peer review + human approval"]
    J --> K["Merge approved release baseline"]
```

`main`은 검수된 안정 기준선, `develop`은 통합 개발, 작업 브랜치는 담당 업무별로 사용합니다. 두 기준 브랜치의 직접 Push와 Force Push는 금지하며, 작성자 외 최소 1명 리뷰와 사람 승인 후 Merge합니다. 이 운영 규칙은 기술적 보호 규칙의 적용을 보장한다는 뜻이 아닙니다.

변경 전 기존 Worktree·사용자 변경 확인 → 승인된 범위 구현 → 테스트 및 CHANGELOG → 단계별 Git 승인 → PR 및 교차 검수 → 통합 검증. 구체적인 운영 절차는 [CONTRIBUTING.md](CONTRIBUTING.md)와 [AGENTS.md](AGENTS.md)를 따릅니다.

## Development Roadmap

| 기간 (2026년) | 목표 | 상태 |
| --- | --- | --- |
| 12/14–16 | 기획, Git 기준선, 설계·데이터 검수 | ACTUAL / 일부 PARTIAL |
| 12/21–22 | 합성 데이터 기반 FE 첫 화면 흐름·차트, BE 검증 Foundation 및 연동 | ACTUAL — 합성 연동 QA 보고 / 후속 구현 진행 |
| 12/22–23 | 승인 데이터·차트·콘텐츠 연동 및 통합 QA | PLANNED — 계약·호환성·제공 승인 조건 |
| 12/24 | 예비 발표 | PLANNED |
| 12/25–28 | 수정, 최종 QA, 배포·제출 준비 | PLANNED — 승인 조건 |
| 12/29 | 최종 발표 및 결과 인계 | PLANNED |

교육 과정의 72시간 과제 일정에 맞추어 필수 기능과 검증을 우선합니다.

## Getting Started

현재 원격 저장소는 **문서 및 초기 개발 구조 기준선**입니다. 원격에서 바로 실행 가능한 완성 앱이나 설치·실행 절차는 아직 검증되지 않았습니다.

1. 저장소 코드와 현황을 확인합니다. 개발 기준 브랜치는 `develop`이며 최신 상태와 [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md)를 검토합니다.
2. 이미 로컬 작업 환경이 있다면 새 Clone 또는 Worktree 생성 전에 기존 작업을 보호합니다.
3. 로컬 저장소에서 읽기 전용으로 상태를 확인할 수 있습니다.

   ```bash
   git branch --show-current
   git rev-parse HEAD
   git status --short --branch
   ```

4. 승인된 업무별 로컬 개발 지침과 데이터 범위에 따라 구현·시험합니다.

Frontend 미리보기나 FastAPI 실행 명령, 설치 명령, 의존성 버전은 원격 소스와 재현 시험이 확보된 뒤 문서에 추가합니다. 검증되지 않은 명령을 실행 방법으로 안내하지 않습니다.

## QA & Fact-Check

| 검증 영역 | 확인 내용 |
| --- | --- |
| Source & eligibility | 출처, 이용권, 관측일, 유효 본편 자격 및 제외 기준 |
| Data quality | 버전, SHA-256, 스키마, 필드 타입, 중복, 결측, 분모, 모집단 |
| Analytics | 공통 집계·필터·값·단위 및 Power BI ↔ 웹 비교 |
| Frontend | 실제 브라우저 탐색, 필터, 반응형, 접근성, Console/Network, 오류 처리 |
| Backend | 검증 정상·실패·무결성, 기존 Foundation 회귀 및 산출물 보호 |
| News content | 기사·영상·저널의 수치·출처·날짜·한계·AI 표시 |
| Release | 데이터 및 코드 공개 적합성, 재현 시험, 인적 승인, 배포·복구 점검 |

시험 결과는 PASS / FAIL / PARTIAL / BLOCKED / NOT TESTED로 기록합니다. 합성 시험, 로컬 시험, 원격 통합 시험을 혼동하지 않으며 검증되지 않은 주장은 공개하지 않습니다.

## Security & Governance

이 저장소의 운영 방향은 **PUBLIC / GitHub Free 유지**입니다. 공개 저장소는 데이터·설계·콘텐츠의 공개 허가를 의미하지 않습니다.

- 승인된 소스·테스트·문서·경량 공개 자료만 GitHub에 등록합니다. 원본 및 대용량 데이터, PBIX, ZIP, 미승인 기사/영상/저널, 개인정보, 내부 링크·작업 기록은 승인된 비공개 저장 위치에서 관리합니다.
- API Key, Token, 실제 인증 값 및 환경설정 파일을 올리지 않습니다. `.env.example`은 비밀이 없는 예시 용도입니다.
- `.gitignore`는 우발적 추적을 줄일 뿐 이미 추적된 정보나 과거 이력을 삭제하지 않습니다. Stage 전 정확한 변경 경로와 파일 내용을 확인합니다.
- 최소 권한, 개인별 인증, 교차 리뷰, 별도 Git 작업 승인 및 공개 승인 절차를 유지합니다. 내부 작업 자료는 지정된 팀원만 접근 가능한 권한으로 관리하며, 공개 저장소에 쓰는 PR 설명과 작업 기록도 같은 안전 기준을 적용합니다.
- 문제를 발견하면 추가 공개를 중단하고 승인된 팀의 비공개 연락 채널로 보고합니다. 실제 민감정보를 공개 이슈나 PR에 복사하지 않습니다.

2026-12-21 기준 저장소 단위 기술적 보호 규칙과 Ruleset은 미설정이며, 자동 CI 실행 기록도 확인되지 않았습니다. 상위 조직 규칙은 별도 확인 대상입니다. 수동 단계별 승인 및 독립 리뷰를 생략하지 않습니다.

세부 정책: [SECURITY.md](SECURITY.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [AGENTS.md](AGENTS.md) · [PR Template](.github/pull_request_template.md) · [CHANGELOG.md](CHANGELOG.md) · [.gitignore](.gitignore) · [.gitattributes](.gitattributes)

## Current Project Status

2026-12-21 KST 기준. **ACTUAL**은 확인된 원격 상태 또는 기존 로컬 검증 보고를 의미합니다. **PLANNED**는 승인된 기술 방향·계획, **NOT TESTED**는 시험 증거가 없는 상태입니다. **HOLD / PARTIAL**은 보류·제한을 뜻합니다.

| 작업 | 현재 상태 | 근거 범위 |
| --- | --- | --- |
| DEV-01/02 | ACTUAL — 문서 PR develop 통합 및 로컬 Pre-flight PASS 보고 | 기존 작업 보호; main 반영 및 최종 승인 대기 |
| DEV-03 | ACTUAL — Static-first Hybrid 개발 방향 결정 | 로컬 구현 기준; 통합 QA 미실행 |
| DEV-04 | PARTIAL — v2 후보 기술 검증 보고 | Data Contract v0.4 변경안 미승인, 실제 FE/BE v2 호환 NOT TESTED; 실데이터 제공·공개 HOLD |
| DEV-06 | ACTUAL — UX 설계 및 로컬 화면 검수 보고 | 최종 실데이터 화면·접근성 종합 검수 미완료 |
| DEV-07 | ACTUAL — 로컬 합성 데이터 연동 QA 보고 / 후속 구현 진행 | 비브라우저 33 PASS 및 별도 브라우저 시험 14 PASS 보고; 실데이터 검증 미실행 |
| DEV-08 | ACTUAL — 로컬 합성 Snapshot 및 검증 QA 보고 | 자동화 107 PASS 보고; 기존 FastAPI Foundation 유지; 실데이터 공급 HOLD |
| DEV-09 | HOLD — 서비스 DB | 필요성 검증 및 승인 전 미구축 |
| DEV-10/11 | PARTIAL — 차트 후보 기술 검증 및 콘텐츠 연동 준비 | 실데이터 8종 웹 차트·최종 콘텐츠 교차 검수 대기 |
| DEV-12/13/14 | NOT TESTED — 최종 통합 QA·배포·인계 | 실제 운영·최종 제출 검증 및 승인 전 |

위 로컬 QA 수치는 12/21 담당자 인계 보고에 근거하며, 서로 다른 시험 범위를 합산한 전체 시스템 합격 수치가 아닙니다. 이 README 갱신에서 실제 소스와 시험을 다시 실행한 것은 아니며, 원격 develop은 여전히 문서와 초기 구조 기준선입니다. 실데이터 v2 호환성·통합 QA·공개 승인과 배포는 별개입니다.

공개 저장소의 기술 내용은 개발 및 검수의 결과에 따라 갱신됩니다.

## Future Development

P0 필수 요구의 검증을 우선하며, 실제 필요성이 확인된 기능을 단계적으로 확장합니다.

- 상이한 8종 이상 시각화와 검증된 필터, 접근성 및 데이터 다운로드
- 기사·BI·AI 영상·뉴스저널의 일관된 수치와 근거 연결
- 검수 가능한 Static JSON 버전·오류 표시·정적 배포 및 복구
- 동적 조회 또는 권한·데이터 갱신 요구가 생길 경우 읽기 전용 API 또는 DB 검토
- AI Agent 기반 탐색은 선택 기능으로 검토하며, 검증되지 않은 추론을 기사에 반영하지 않음

**TEAM PENTAGON · Evidence before conclusions.**
