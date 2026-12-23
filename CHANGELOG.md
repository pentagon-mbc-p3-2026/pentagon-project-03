# Changelog

[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) 방식으로 모든 코드·문서 변경과 필요한 이유를 기록한다. 기존 기록을 보존하고 변경 없는 조회는 기록을 추가하지 않는다. 파일 변경 없는 관리 작업은 작업일지에 기록한다. 정식 Release는 별도 승인 이후 생성한다. Unreleased는 아직 릴리스되지 않은 변경이며 Commit·배포 완료를 의미하지 않는다.

## [Unreleased]

### Added

- 2026-12-14 (Final Repository Hardening): .gitattributes를 생성하여 Windows/macOS 협업의 텍스트 줄바꿈과 바이너리 처리 기준을 Repository 단위로 명시.

- 2026-12-14: frontend, backend, database, analysis, content, tests, scripts, docs, .github/workflows 및 빈 폴더용 .gitkeep 생성.
- AGENTS.md, CONTRIBUTING.md, SECURITY.md, CHANGELOG.md와 PR 템플릿 작성.
- 범용 초기 .gitignore 및 주석 기반 .env.example 작성.

### Changed

- 2026-12-14 (DEV-01 / DEV-02 / GH-23): AGENTS.md의 초기화 전용 Branch·Commit·로컬 작성 제한을 개별 작업 명세 확인 규칙으로 교체하여 후속 개발과의 충돌을 제거. 프로젝트 목적과 기존 코드·데이터·비밀정보 보호 규칙은 유지.
- GH-23: README.md에 PR #1 develop 통합 SHA·병합 시각·이전 18개 파일 검증 기록과 전체 환경 PARTIAL 상태를 반영. DOMI 제공 승인·권한 정보와 독립 미검증 사항을 구분하여 구축 완료 범위의 오해를 방지.
- GH-23: AGENTS.md, CONTRIBUTING.md, README.md에 팀원별 작업 Branch 자율 관리, 업무 담당자의 유효한 승인, 공통 영향 변경의 별도 협의·승인을 명시. 초기 관리 작업 예외와 현재 운영을 구분하고 main/develop 직접 Push 및 Force Push 금지를 유지.
- GH-23: 세 운영 문서의 과거 QA 전용 보고·줄바꿈 제한을 지속 운영 기준으로 정리하고 Commit Description에 AI Assistance·Human Approval을 명시. CHANGELOG 기존 이력을 보존하고 이번 변경 내용과 이유를 추가하여 승인·작업 추적 기준을 유지.

- 2026-12-14 (Final Repository Hardening): README.md 구조에 .gitattributes를 추가하고 README.md, CONTRIBUTING.md, AGENTS.md에 LF/CRLF·binary·UTF-8 정책 및 무단 정규화 금지를 반영. 기존 파일의 일괄 변환 없이 정책 적용과 현재 바이트 상태를 구분하도록 보완.
- AGENTS.md의 작업 범위를 최신 승인에 맞추고 실제 Git 작성자와 AI 지원 주체를 구분하도록 명시.

- 기존 README 제목·소개를 보존하고 프로젝트 맥락, 팀·일정, 구조, 운영·데이터·보안 정책, 미구축 상태와 승인 절차를 보완.

- 2026-12-14 (DEV-02 / GH-10 ~ GH-18 최종 QA): AGENTS.md, CONTRIBUTING.md, README.md 및 PR 템플릿에 모든 Git 작업의 기록 의무, Commit 제목·상세 설명, Changes/Diff 검토, Push 전후 검증, 작업일지 및 사람 승인 기준을 추가하여 변경 추적 누락을 방지.
- DOMI 전용 Windows 경로와 팀 공통 Repository Root 기준을 구분하고 Windows/macOS WORKSPACE·UTF-8·줄바꿈·대소문자 주의사항을 보완하여 다른 팀원에게 절대 경로가 강제되지 않도록 명확화.
- main/develop 직접 Push 금지와 명시적으로 승인된 최초 브랜치 등록 등 관리 작업 예외를 문서 간 통일.
- README.md, CONTRIBUTING.md, SECURITY.md에 5명 초대 발송과 수락·권한·접근 미검증 상태를 구분하여 권한 부여 완료로 오해하지 않도록 보완.
- CHANGELOG 자체의 기록 범위·이유·분류 기준을 보완하고 기존 초기화 기록을 보존.

### Fixed

- CONTRIBUTING.md의 제목만 있는 Commit 예시를 필수 상세 설명을 작성하는 절차로 수정하여 변경 기록 의무와의 불일치를 해소.

### Removed

- 없음.

### Security

- 2026-12-14 (Final Repository Hardening): .gitignore에 *.key, *.pem, *.p12, *.pfx, *.ppk, *.jks, *.keystore를 추가하여 기존 전용 경로 밖 비밀키·인증 컨테이너의 우발적 추가 위험을 줄임. 기존 규칙은 보존.
- SECURITY.md와 공통 운영 문서에 공개 인증서 예외의 내용·공개 권한 검토 및 DOMI 승인, 기존 추적 비밀과 모든 유출을 막을 수 없는 ignore 한계를 명시. 이전 QA의 경로 밖 확장자 제한 기록은 당시 상태의 이력으로 보존.

- SECURITY.md에 인증서·개인키의 전용 경로 보관, 경로 밖 확장자 자동 제외의 한계, 원본 이용권·공개 가능 여부 확인 및 패턴 검사와 전문 보안 감사의 차이를 명시. .gitignore와 .env.example은 변경하지 않음.

### Changed

<!-- BEGIN DEV-01-02-FINAL-STAGE-READINESS-R2-BE -->
- Task ID: DEV-01/02-FINAL-STAGE-READINESS-R2 / DEV-08.
  - Author: CODEX (변경 기록 편집); Owner: DOMI; Backend Owner: 06_BACKEND_02.
  - Date / KST: 2026-12-23.
  - Branch: feat/backend-foundation.
  - Purpose: 최종 승인 Backend 소스 8개 등록 범위와 공개 Health 실행·시험 경계를 문서화하고 내부 데이터 검증 기록과 구분.
  - Actual changed files: 이번 R2에서 수정한 파일은 Root CHANGELOG.md뿐이다. 아래 소스는 기존 미추적 구현이며 이번에 수정하거나 Stage·Commit·Push하지 않았다.
  - Changes — 등록 예정 8개: backend/__init__.py, backend/data_loader.py, backend/main.py, backend/requirements-dev.txt, backend/requirements.txt, backend/schema_v2.py, backend/schema_validator.py, tests/test_health.py.
  - Changes — 제외·보존: B01 backend/DEV08_03_CHANGELOG.md, B02 backend/DEV08_04_R1_CHANGELOG.md, B04 backend/analytics_inspection.py, B11 backend/snapshot.py, B12 backend/synthetic_v2.py, B13 tests/test_data_serving.py, B14 tests/test_data_serving_v2.py. 실제 데이터·생성 Snapshot·Fixture·내부 QA 출력도 이번 공개 등록 범위에 포함하지 않는다.
  - Changes — 실행 범위: Health 실행은 __init__.py·main.py·requirements.txt와 설치된 의존성, Health 시험은 test_health.py·requirements-dev.txt와 pytest/httpx 환경이 필요하다. data_loader.py·schema_validator.py·schema_v2.py는 검증 소스이며 완전한 데이터 제공 API 또는 Snapshot 생성기가 아니다. B13/B14는 제외된 B04/B11/B12 등에 의존하므로 공개 8개 묶음의 테스트로 안내하지 않는다.
  - Validation: 수용된 FINAL-STAGE-READINESS-R1의 Backend 8/8 SHA MATCH를 참조한다. 기존 218 PASS는 당시 내부 합성 v1/v2 Backend 전체 시험, 29/29 PASS는 별도 후속 합성 계약 호환·오류 경로, Web Adapter 7/7 PASS는 Node 모의 전송 기반 Frontend adapter 범위다. 서로 합산하거나 공개 8개 묶음의 실행 결과로 표시하지 않는다. 이번 코드 분석·설치·서버·시험 재실행 없음.
  - Known Limitations: 등록 예정 상태이며 실제 원격 등록·통합 완료가 아니다. Public Edition BLOCKED, Production Deployment HOLD. 내부 전체 데이터 시험·R6 앱 실행·실데이터 공개는 이번 승인 범위 밖이다. 기존 CHANGELOG의 다른 미커밋 항목은 보존하고 이번 Stage 대상에서는 제외한다.
  - Human Approval: DOMI의 FINAL STAGE READINESS R2에 따른 이 Worktree Root CHANGELOG.md 제한 편집만 승인. Stage / Commit / Push / PR Modification / Merge는 NOT AUTHORIZED.
  - AI Assistance: CODEX — 승인 범위 변경 기록 작성 및 Diff·무결성 확인; CT — 지정 Reviewer, 이번 변경 검토 완료를 주장하지 않음.
<!-- END DEV-01-02-FINAL-STAGE-READINESS-R2-BE -->
