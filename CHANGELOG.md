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

<!-- BEGIN DEV-01-02-FINAL-STAGE-READINESS-R2-FE -->
- Task ID: DEV-01/02-FINAL-STAGE-READINESS-R2 / DEV-07 / DEV-12.
  - Author: CODEX (변경 기록 편집); Owner: DOMI; Frontend Owner: 05_FRONTEND_01.
  - Date / KST: 2026-12-23.
  - Branch: feat/web-foundation.
  - Purpose: 최종 Frontend 호환 모듈 5개 등록 범위, ALIGN-01 freeze 및 RESET FIX1 공식 종결·재현 경계를 기록.
  - Actual changed files: 이번 R2에서 수정한 파일은 Root CHANGELOG.md뿐이다. 아래 기존 소스와 동결 HTML·Fixture·미디어·QA 증거·재현 도구는 수정·이동·삭제하지 않았다.
  - Changes — 등록 예정 5개: frontend/compat/handoff.js, frontend/compat/snapshot.js, frontend/compat/synthetic-v2.js, frontend/js/data-loader.js, frontend/js/world-model.js. Stage·Commit·Push 및 develop/main 통합 완료를 의미하지 않는다.
  - Changes — ALIGN-01 / RESET FIX1: ALIGN-01 동결 이력을 보존하고 공유 Reset을 00으로 복원한 FIX1의 공식 종결을 반영한다. 첫 진입 11은 유지된다. RESET HTML SHA-256: f7071532f6c9526f2717dc13395e5444c61a49bde3cf8fe43433b71be26d363e. Internal Presentation Edition APPROVED는 제공된 내부 발표 승인 범위이며 공개 허가가 아니다.
  - Changes — 재현: 기존 build.py는 frozen ALIGN HTML과 이전 Reset 동작을 생성한다. FIX1 전체 재현에는 build.py 다음 patch.py 적용이 필요하며, 이미 검증된 frozen HTML이 있으면 patch 단계부터 가능하다. patch.py는 입력 SHA를 검사하고 별도 출력 위치에 같은 파일명으로 생성한다. 이번에 재빌드하지 않았다.
  - Changes — 제외·보존: HTML, RUN/QA ZIP, Fixture·manifest/payload, 미디어, QA 원본, build.py·patch.py 등 RESET 재현 도구는 이번 공개 등록 범위 밖이다. 5개 모듈을 완전한 R6 공개 실행판으로 표시하지 않는다.
  - Validation: 수용된 FINAL-STAGE-READINESS-R1의 Frontend 5/5 SHA MATCH를 참조한다. 기존 DEV-12 독립 RESET FIX1 집중 QA 54/54 PASS, FAIL 0을 보존한다. 수정 전 ALIGN-01 독립 R4 44 PASS / 4 FAIL 및 FE 자체 8/8 기록을 삭제하거나 독립 QA로 합산하지 않는다. Web Adapter 7/7 PASS는 Node 모의 전송 검증이며 전체 R6 실행 검증과 별개다. 이번 코드 분석·시험·서버·재빌드 없음.
  - Known Limitations: 전체 R6 PARTIAL, Public Edition BLOCKED, Production Deployment HOLD. 데이터 누락 재진입·실기기·최종 미디어·실데이터 검증은 기존 미검증 범위를 유지한다. 기존 CHANGELOG의 다른 미커밋 항목은 보존하고 이번 Stage 대상에서는 제외한다.
  - Human Approval: DOMI의 FINAL STAGE READINESS R2에 따른 이 Worktree Root CHANGELOG.md 제한 편집만 승인. Stage / Commit / Push / PR Modification / Merge는 NOT AUTHORIZED.
  - AI Assistance: CODEX — 승인 범위 변경 기록 작성 및 Diff·무결성 확인; CT — 지정 Reviewer, 이번 변경 검토 완료를 주장하지 않음.
  - Task ID: DEV-01/02-FINAL-STAGE-EXECUTION-R2 — LF NORMALIZATION RESOLUTION.
    - Author: 김형석(DOMI).
    - Date: 2026-12-23 KST.
    - Branch: feat/web-foundation.
    - Purpose: LF 정규화된 Git Index SHA-256 승인 기록. 기존 원본 SHA와 Index SHA는 별도 식별값으로 유지한다.
    - Changes / F02 frontend/compat/snapshot.js: 원본 3,001 bytes, SHA-256 d20991ee113bba3f91e2e9e6ccbf4553559100eaac466c52d65be7ef4f3fd61f; 승인 Index 3,000 bytes, SHA-256 c5250b4f6ca47b56dc7315e88d8c239bbd19719fc5e7228879459746ed74f60f.
    - Changes / F03 frontend/compat/synthetic-v2.js: 원본 8,283 bytes, SHA-256 1a3aee4065d6d74a5be9d4a613fb6aba31cd3c0317de55a538beeadbc70cb3c1; 승인 Index 8,282 bytes, SHA-256 34708f75f97194b2f1e9a33ca01e0e66471c970b9d703872c8cd7d36e0ff006b.
    - Validation: R1의 15 MATCH / 2 MISMATCH 및 중단 이력을 보존한다. 기존 검증에서 .gitattributes의 text eol=lf에 따른 CRLF→LF 변환 결과가 실제 Index 바이트와 일치함을 확인했다. DOMI가 위 두 정규화 Index SHA를 수용했다. 신규 기술 분석·시험은 실행하지 않았다.
    - Human Approval: DOMI가 정규화 Index SHA, VS Code Staged Changes 2/9/6개 및 잔여 Changes를 확인·승인했다. Documentation README의 기존 Markdown hard-break 공백 2건(12행·440행)만 허용한 예외이며 다른 whitespace 오류는 일괄 허용하지 않는다. 이번에는 Frontend CHANGELOG 승인 이력 추가와 해당 추가분의 제한적 Stage만 승인했다. Commit / Push / PR Modification / Merge는 NOT AUTHORIZED.
    - Protection: 원본 JavaScript, 기존 .gitattributes, README, Backend CHANGELOG, pins.json, 내부 RESET FIX1 동결본 및 기존 QA 결과는 변경하지 않는다. 기존 Frontend CHANGELOG staged 기록과 미승인 unstaged hunk도 보존한다.
    - Known Limitations: 내부 빌드의 고정 원본 SHA와 정규화된 Git Index SHA는 동일하지 않다. 이번 승인은 공개 소스 등록 범위에만 적용하며 완전한 공개 실행판 또는 공개 재현판 승인이 아니다. Public Edition BLOCKED; Production Deployment HOLD.
    - AI Assistance: CODEX / CT — CODEX 승인 기록 반영 및 Index 검증; CT 지정 Reviewer, 이번 기록의 독립 검토 완료를 주장하지 않음.
<!-- END DEV-01-02-FINAL-STAGE-READINESS-R2-FE -->
