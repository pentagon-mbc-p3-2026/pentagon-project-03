# 공동 개발 지침

## 브랜치 전략

| 브랜치 | 목적 / 시작점 |
| --- | --- |
| main | 검증된 안정 버전 |
| develop | 통합 개발 및 검수 |
| feat/* | 기능 개발 / 최신 develop |
| fix/* | 오류 수정 / 최신 develop |
| docs/* | 문서 / 최신 develop |
| test/* | 테스트 / 최신 develop |
| chore/* | 개발 환경·설정 / 최신 develop |
| hotfix/* | 긴급 수정 / 최신 main |

일반 PR Base는 develop이다. 검수된 develop → main PR로 안정 버전을 반영한다. main 및 develop 직접 Push를 금지한다. Force Push를 금지한다. hotfix는 main 대상 PR로 검수하고 동일 수정의 develop 반영도 작업 브랜치와 별도 PR로 진행한다.

작성자 외 최소 1명 리뷰 및 사람 승인 후 Merge한다. PUBLIC 저장소 운영 결정과 실제 보호 규칙 적용 여부를 구분하며 기술적으로 강제된 상태로 가정하지 않는다. 미적용·미확인 상태에서도 수동 교차 검수와 승인을 준수한다. [GitHub 보호 브랜치 지원 범위](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)를 참고한다.

## 팀원 자율 개발과 승인 범위

팀원은 자신의 담당 업무와 합의된 범위에서 작업 Branch를 자율 생성·관리하며 개인별 고정 Branch를 강제하지 않는다. 담당 업무의 일상적인 AI 구현, Stage, Commit, Push는 해당 업무 담당자의 유효한 승인 범위를 따른다. 이미 승인된 범위는 유지하되 범위를 벗어나는 작업은 실행 전에 확인한다.

공통 DB Schema, API Contract, 다른 팀원의 작업, 신규 의존성, 권한, 외부 공개, 비용 및 배포는 관련 담당자와 별도로 협의하고 승인받는다. 데이터 삭제, Branch 삭제, Git 이력 재작성, 외부 서비스 이용 및 GCP 설정도 별도 사전 승인이 필요하다. PR 생성과 Merge는 개별 작업의 승인 범위를 확인하고 Merge는 작성자 외 최소 1명 교차 검수와 사람 승인 이후 수행한다.

작업 시작 전 작업 ID·Branch·기준 SHA·허용 변경 범위·완료 기준을 확인한다. 승인 없는 Git 변경 작업을 금지하며 문서 수정 허가를 Branch/Worktree 생성, Stage / Commit / Push / PR / Merge 허가로 확대하지 않는다. 최초 브랜치 등록 등 당시 승인된 초기 구축 작업을 현재 main/develop 직접 Push의 예외로 해석하지 않는다.

## 계정과 WORKSPACE

팀원별 계정을 사용하며 계정·비밀번호를 공유하지 않는다. 권한 목표는 승인된 관리자 Admin, 팀원별 필요 Write, 강사 검수용 Read다. 실제 권한·접근 검증은 별도 확인하며 미확인 결과를 완료로 보고하지 않는다. 개인 계정과 권한 설정 증빙은 승인된 비공개 작업 기록으로 관리한다.

각 팀원은 Windows/macOS별 승인 WORKSPACE 내부에서만 프로젝트 작업을 한다. 실제 절대경로는 개별 작업 명세로 확인한다. EZ 및 다른 금지 경로에서는 Clone, Git 초기화, 프로젝트 파일·패키지·가상환경·테스트 파일 생성, 앱 실행용 작업 디렉터리 사용을 금지한다. OS 사용자 설정·인증 저장소는 프로젝트 경로와 구분한다. 팀 공통 기준은 Git Repository Root다. 기존 Steam·Frontend·Backend 등 목적별 Worktree의 작업과 미커밋 파일을 보존한다.

UTF-8로 문서를 저장하고 기존 파일의 줄바꿈을 불필요하게 변환하지 않는다. 파일명과 링크의 대소문자를 정확히 맞추며 대소문자만 다른 파일을 만들지 않는다. Git 설정은 읽기 전용으로 확인하며 Global/System 설정과 전체 줄바꿈 변환은 별도 승인 없이 수행하지 않는다. .gitattributes는 2026-12-14 최종 보완 승인으로 도입했으며 추가 정책 변경도 검토한다. macOS의 경로 확인은 `pwd`, 파일 확인은 `ls -la`로 대체할 수 있다. Git 명령은 Repository Root에서 실행한다.

## 공식 공동 개발 순서

작업 환경 확인 → 최신 기준선 및 범위 확인 → Branch/Worktree 생성 승인 후 독립 작업 환경 구성 → 구현 → 자체 테스트 → Source Control Changes 및 Git Diff 검토 → CHANGELOG 업데이트 → Commit 제목 및 상세 설명 작성 → Stage 승인 및 Stage → Commit 승인 및 Commit → Push 전 검증·승인 및 Push → 원격 상태 검증 → PR 생성 승인 및 PR → 팀원 교차 검수 → 별도 Merge 승인 및 Merge → 통합 테스트 → 작업일지 기록.

## Windows PowerShell 작업 절차

아래는 작업별 승인 범위 안에서 사용하는 절차 예시다. 해당 업무 담당자의 유효한 승인 범위를 먼저 확인하고 허용되지 않은 단계는 실행하지 않는다. 개인 절대경로는 개별 승인 작업 명세에서 확인하며 공개 문서에 노출하지 않는다. EZ 및 금지 경로에서 프로젝트 작업을 하지 않는다.

### 1. 작업 경로와 Git 상태

```powershell
# 승인된 작업 폴더의 터미널에서 실행한다.
Get-Location
git rev-parse --show-toplevel
git status
git branch -a
git branch -vv
git remote -v
git log -1 --oneline
Get-ChildItem -Force
```

예상 결과: 경로와 공식 원격이 일치한다. 기존 코드·문서를 먼저 읽는다. 예상하지 못한 변경은 보존하고 보고하며 깨끗한 작업 트리를 확인하기 전 이동·동기화하지 않는다. 원격 URL·로그 등에 인증값이나 개인정보가 포함되면 외부 출력 전에 마스킹한다.

### 2~3. 최신 코드 확인 및 승인된 작업별 Branch

기존 업무 Worktree를 전환하는 용도가 아닌, 깨끗하고 승인된 독립 환경에서만 다음 예시를 적용한다. fetch, pull, switch, Branch 생성은 해당 단계가 승인된 경우에 한한다.

```powershell
git ls-remote --heads origin refs/heads/develop
git rev-parse HEAD
git status --short --branch
```

원격 develop SHA와 승인 기준선이 일치하는지 먼저 확인한다. 작업별 Branch 또는 Worktree는 해당 생성 승인 후 독립 환경에서 구성한다. 최신 객체가 없거나 변경이 감지되면 담당자에게 보고하고 승인된 동기화 방법을 확인한다. 기존 Branch·Worktree를 임의 전환·삭제·정리하지 않으며 강제 Reset/Push하지 않는다.

### 4~5. 개발·자체 테스트·변경 기록

작게 변경하고 관련 검증을 실제 실행한다. 앱 설치 및 실행 절차는 원격 소스와 재현 시험이 확보된 경우에만 안내한다. 모든 코드·문서 변경과 이유를 CHANGELOG에 기록한다. Source Control Changes와 Diff 검토 및 상세 기록 정책은 아래를 따른다.

```powershell
git diff --check
git diff
git status --short
git ls-files --others --exclude-standard
git check-ignore -v --no-index -- .env .env.example
```

예상 결과: diff 오류가 없고 변경 파일을 확인할 수 있다. `.env`는 제외, `.env.example`은 추적 가능해야 한다. `check-ignore -v`의 `!` 출력은 제외 해제이다. 신규 미추적 파일은 일반 diff에 나오지 않으므로 내용도 별도 읽는다.

### 6~7. 승인 후 Commit / Push

다음 파일명은 문서 변경 예시다. 제목·상세 설명·CHANGELOG를 준비하고 Stage 승인을 받은 후 실제 검토한 파일만 명시적으로 Stage한다. Commit은 별도 승인 후 실행하고 `git commit`이 여는 편집기에 아래 필수 제목·상세 설명을 모두 입력한다. 편집기가 설정되지 않았다면 실행을 멈추고 승인된 작성 수단을 확인한다.

```powershell
git add -- README.md CHANGELOG.md
git diff --cached --check
git diff --cached
# Commit은 별도 승인 후 실행: git commit

```

예상 결과: 검토한 파일이 제목과 상세 설명을 포함하여 Commit된다. 아래 Push 전 검증과 승인을 거친 후에만 Push한다. 비밀·대용량 자료·타인의 변경이 포함되면 중단한다.

### 8~11. PR·리뷰·승인된 Merge·통합 테스트

GitHub에서 PR 생성 승인을 받은 후 작업 브랜치 → develop PR을 만들고 [PR 템플릿](.github/pull_request_template.md)을 채운다. 작성자 외 최소 1명에게 리뷰를 요청하고 수정 사항을 재검증한다. 승인된 담당자가 별도 Merge 승인을 받아 병합한 후 관련 통합 테스트를 실행·기록한다. 현재 미구축 테스트는 NOT TESTED로 기록한다. 최종 안정 버전은 검수된 develop → main PR로 진행한다.

## 변경 기록 의무화

사람과 AI 모두 모든 Git 작업의 실제 수행 내용을 기록한다.

- DOCUMENTATION FIRST
- NO DOCUMENTATION, NO COMPLETION
- NO CHANGE DOCUMENTATION, NO COMMIT
- NO APPROVAL, NO PUSH
- NO REVIEW, NO MERGE

모든 Commit 전 VS Code Source Control의 Changes와 Git Diff에서 생성·수정·삭제 파일, 변경 이유·범위, 의도하지 않은 변경, 비밀정보, 팀원 영향을 확인한다. Changes는 영구 기록이 아니므로 구체적인 Commit 제목, 상세 설명, CHANGELOG를 모두 작성한다. 제목은 `<type>: <actual change summary>`이며 type은 feat / fix / docs / test / chore / refactor / security / perf를 사용한다. `update`, `changes`, `test`, `fix stuff`, `done`, `final` 같은 모호한 제목은 금지한다.

모든 Commit Description에 Task, Author, Date, AI Assistance, Human Approval, Purpose, Changes, Verification, Impact, Pending을 작성한다. 실제 작업자·날짜·변경 이유·주요 파일·실행한 테스트와 결과·영향·미해결 사항을 기록한다. 미실행 테스트는 미실행으로 구분하고 인간 승인·검수를 AI가 대신 주장하지 않는다. 상세 양식과 절차는 아래 양식을 따른다.

모든 코드·문서 변경은 CHANGELOG의 Unreleased에 실제 변경과 이유를 기록한다. Added / Changed / Fixed / Removed / Security를 사용하고 기존 이력을 보존하며 승인 전 정식 Release를 생성하지 않는다. 변경 없는 조회는 CHANGELOG 수정이 필요 없다. 파일 변경 없는 브랜치 등록·권한 설정·배포 등은 작업일지에 기록한다.

Push 전 Branch·Remote·Commit Hash·제목·상세 설명·CHANGELOG·Working Tree·승인을 확인한다. Push 후 원격 Branch·Commit Hash·Upstream·성공 여부를 검증한다. 파일 변경 없는 Push는 기존 Commit 기록을 재사용하고 실제 결과를 작업일지에 남긴다.

PR에는 작업 ID·담당자·목적·실제 변경·주요 파일·변경 이유·테스트 방법과 결과·데이터 및 보안 영향·팀원 영향·CHANGELOG·미해결 사항·리뷰 요청을 포함한다. 일반 PR Base는 develop이며 작성자 외 최소 1명 교차 검수와 사람 승인 후 Merge한다.

주요 Git 작업 후 작업 ID·실제 날짜와 시간(시간대 포함)·작업자·내용·Branch·Commit Hash·PR URL·테스트 결과·승인 상태·오류 및 미해결 사항·다음 작업을 작업일지에 남긴다. 생성되지 않은 Commit이나 PR은 없음으로 기록한다. 작업일지와 보고서는 승인된 팀 기록 위치에 보존한다. PUBLIC 문서 및 PR에는 공개 승인된 참조 정보만 기록한다. 보고와 외부 기록의 위치·권한은 개별 작업의 승인 범위를 따른다.

### Commit Description 양식

```text
Task:
Author:
Date:
AI Assistance:
Human Approval:

Purpose:
- 작업 목적 및 변경 이유

Changes:
- 실제 변경 내용
- 생성 및 수정된 주요 파일

Verification:
- 실제 실행한 테스트와 결과
- 미실행 항목은 미실행으로 구분

Impact:
- 다른 기능 및 팀원에게 미치는 영향

Pending:
- 미해결 사항 및 다음 작업
```

작성자는 실제 작업자이며 AI 기여와 사람 승인 여부를 구분한다. Date는 실제 작업 날짜를 사용한다. 승인 전에 Git 설정의 작성자 정보를 임의로 변경하지 않는다. 공개 기록에는 승인되지 않은 개인 식별정보·비공개 작업 기록·내부 링크를 포함하지 않는다.

### Push 검증 예시

아래 명령은 해당 업무 담당자가 Push를 승인한 작업 Branch에서만 사용한다. 예시 Branch명을 실제 승인 대상과 대조한다.

```powershell
git branch --show-current
git remote -v
git rev-parse HEAD
git log -1 --format=fuller
git status
Get-Content CHANGELOG.md -Encoding UTF8
# 대상·제목·상세 설명·CHANGELOG·작업 트리·사람 승인 확인 후
git push -u origin docs/GH-XX-topic
git ls-remote --heads origin refs/heads/docs/GH-XX-topic
git rev-parse HEAD
git rev-parse --abbrev-ref --symbolic-full-name '@{upstream}'
git branch -vv
```

예상 결과: Push 종료 상태가 성공이고 원격 Branch Hash가 로컬 HEAD와 일치하며 Upstream이 origin의 해당 작업 브랜치로 연결된다. 실패하면 성공으로 기록하지 말고 오류와 후속 조치를 작업일지에 남긴다.

## 공통 원칙

[README](README.md)의 데이터 저장 위치·SSOT와 [SECURITY](SECURITY.md)를 따른다. 출처와 버전을 기록하고 실제 데이터·테스트 Fixture를 분리한다. 다른 팀원 작업·역할·권한을 보호한다. 무단 데이터 삭제·스키마 변경, 라이브러리 설치, 외부 서비스·비용·공개·배포는 금지한다. 필요 시 변경과 영향을 제시해 사전 사람 승인을 받는다. 결과 상태는 PASS / FAIL / PARTIAL / BLOCKED / NOT TESTED를 사용하고 미실행 테스트의 성공을 보고하지 않는다.

## 공통 줄바꿈과 비밀정보 파일

Repository Root의 `.gitattributes`를 공통 줄바꿈 기준으로 사용한다. 기본은 `text=auto`, 지정된 문서·소스·설정·`.sh`·`.ps1`은 LF, `.bat`·`.cmd`는 CRLF이며 지정된 이미지·PDF·압축·영상·DB·PBIX는 binary다. 바이너리 속성은 Git 추적 허가를 의미하지 않는다. 파일은 UTF-8로 작성하며 기존 파일을 일괄 변환하지 않는다. 속성 추가만으로 현재 작업 파일의 바이트나 인코딩이 자동 변경되지는 않는다. 향후 승인된 Stage/Checkout에서 줄바꿈이 정규화될 수 있으므로 Diff를 확인한다. Global/System Git 설정 변경과 `git add --renormalize`는 별도 승인 없이 실행하지 않는다. macOS 실제 실행 검증을 하지 않았다면 NOT TESTED로 기록한다.

비밀정보 전용 경로 정책에 더해 `.key`, `.pem`, `.p12`, `.pfx`, `.ppk`, `.jks`, `.keystore`를 제외한다. 공개 인증서 등 예외도 자동 허용하거나 강제 추가하지 않고 파일 내용·공개 권한 검토와 개발 책임자 승인을 받는다. `.gitignore`는 이미 추적된 비밀을 제거하지 않으며 모든 유출을 방지하지 않는다.

파일 생성 없이 `git check-attr text eol diff merge -- README.md .env.example scripts/example.ps1 scripts/example.cmd frontend/public/example.png`로 속성을 확인할 수 있다. 실제 파일 추가 시에도 내용·인코딩·속성을 검토한다.
