# Changelog

[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) 방식으로 모든 코드·문서 변경과 필요한 이유를 기록한다. 기존 기록을 보존하고 변경 없는 조회는 기록을 추가하지 않는다. 파일 변경 없는 관리 작업은 작업일지에 기록한다. 정식 Release는 별도 승인 이후 생성한다. Unreleased는 아직 릴리스되지 않은 변경이며 Commit·배포 완료를 의미하지 않는다.

## [Unreleased]

### Added

- 2026-12-22 · 시작코드 5장 전체를 임시 복제본에서 실행하며, 전 장 성공과 검증을 마친 경우에만 새 결과 폴더를 생성하는 내부 QA 실행 도구와 원본 CSV 대조 도구 및 회귀 시험을 추가했다. 기존 운영 코드와 데이터는 변경하지 않는다. [실행 안내](docs/ATOMIC_QA_GUIDE.md)

- 2026-12-16 · V1.0 후보 수와 상세 표본의 혼동 및 구버전 JSON 재사용을 점검하기 위해 데이터 검증, 수치 검산, 임시 사본 호환성 검사와 단위 테스트를 추가했다. [검수 안내](docs/QA_GUIDE.md)

- 2026-12-14 (Final Repository Hardening): .gitattributes를 생성하여 Windows/macOS 협업의 텍스트 줄바꿈과 바이너리 처리 기준을 Repository 단위로 명시.

- 2026-12-14: frontend, backend, database, analysis, content, tests, scripts, docs, .github/workflows 및 빈 폴더용 .gitkeep 생성.
- AGENTS.md, CONTRIBUTING.md, SECURITY.md, CHANGELOG.md와 PR 템플릿 작성.
- 범용 초기 .gitignore 및 주석 기반 .env.example 작성.

### Changed

- 2026-12-21 (DEV-01-README-REFRESH): README를 공개용 프로젝트 소개, 연구 질문, 팀 역할, Static-first Hybrid 설계, 실제 원격 폴더 구조, 데이터 흐름, 개발·검수 절차 및 현황으로 개편. 로컬 개발 상태와 원격 등록 상태를 구분.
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

- 2026-12-21 (DEV-01-README-REFRESH-R1): AGENTS.md, CONTRIBUTING.md, SECURITY.md 및 PR 템플릿의 PUBLIC 운영 문구를 통일하고, 승인된 WORKSPACE·기존 Worktree 보호·단계별 Git 승인·개인정보 및 내부 링크 공개 방지 기준을 정정. .gitignore 및 애플리케이션 코드는 변경하지 않음.
- 2026-12-21 (DEV-01-README-REFRESH): 공개용 README에서 내부 저장 위치 및 개인 식별 정보의 직접 참조를 제외하고, 승인된 자료만 등록하는 원칙과 공개 전 검수를 명시. 기존 보안 정책은 유지.
- 2026-12-14 (Final Repository Hardening): .gitignore에 *.key, *.pem, *.p12, *.pfx, *.ppk, *.jks, *.keystore를 추가하여 기존 전용 경로 밖 비밀키·인증 컨테이너의 우발적 추가 위험을 줄임. 기존 규칙은 보존.
- SECURITY.md와 공통 운영 문서에 공개 인증서 예외의 내용·공개 권한 검토 및 DOMI 승인, 기존 추적 비밀과 모든 유출을 막을 수 없는 ignore 한계를 명시. 이전 QA의 경로 밖 확장자 제한 기록은 당시 상태의 이력으로 보존.

- SECURITY.md에 인증서·개인키의 전용 경로 보관, 경로 밖 확장자 자동 제외의 한계, 원본 이용권·공개 가능 여부 확인 및 패턴 검사와 전문 보안 감사의 차이를 명시. .gitignore와 .env.example은 변경하지 않음.
