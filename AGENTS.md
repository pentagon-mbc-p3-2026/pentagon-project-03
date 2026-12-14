# AI 개발 에이전트 공통 지침

## 목표·범위·역할

“게임은 많아졌는데, 우리의 선택권도 넓어졌을까?”를 Steam 데이터로 탐구한다. 공급 다양성·경제적 접근성·언어 접근성·이용자 평가 정보를 다루는 공익적 인터랙티브 데이터 저널리즘이며 결론을 미리 확정하지 않는다.

이번 GH-10 ~ GH-18 / DEV-01·DEV-02는 로컬 Repository Initialization 및 검증만 포함한다. 앱·예제 데이터·Dockerfile·실행 가능한 Workflow는 만들지 않는다.

| 이름 | 역할 |
| --- | --- |
| 박찬흠 | Team Leader / Data |
| 김태윤 | Analytics |
| 김형석(DOMI) | Development |
| 정세윤 | News Content |
| 이진욱 | News Content |
| 강사님 | Instructor / Reviewer |

## 작업 전

- DOMI Windows의 이번 공식 경로는 `C:\WORKSPACE\MBC AI 데이터 저널리즘 PROJECT3\pentagon-project-03`이다. WORKSPACE 내부에서만 작업하며 `C:\Users\EZ`에서 프로젝트 생성·Clone·개발·테스트를 하지 않는다.
- DOMI는 C:\WORKSPACE 내부에서만 프로젝트 작업을 한다. 금지 경로에서는 Clone, Git 초기화, 프로젝트 파일·패키지·가상환경·테스트 파일 생성 및 앱 실행용 작업 디렉터리 사용을 금지한다. OS 사용자 설정·인증 저장소는 프로젝트 경로와 구분한다. 다른 팀원은 Windows/macOS별 WORKSPACE를 사용하며 DOMI 절대 경로를 강제하지 않는다. 팀 공통 기준은 Git Repository Root다.
- 작업 범위를 먼저 확인한다. 기존 코드·README·작업 지침·숨김 파일을 읽고 `Get-Location`, `git rev-parse --show-toplevel`, `git status`, `git branch -a`, `git branch -vv`, `git remote -v`, `git log -1 --oneline` 및 원격 브랜치 최신 상태를 확인한다.
- 이번 브랜치는 `chore/repository-setup`, 기준 Commit은 `3b71477`, 원격은 `https://github.com/pentagon-mbc-p3-2026/pentagon-project-03.git`이다. 경로·저장소·브랜치 불일치 시 변경 없이 중단한다.
- 예상하지 못한 기존 변경이나 다른 팀원 작업을 발견하면 보고한다. 임의 삭제·덮어쓰기·되돌리기·강제 동기화를 금지한다.

## 작업과 검증

- 작은 단위로 개발·검증하고 기존 정상 기능과 타인의 작업을 보호한다. 무관한 변경은 하지 않는다.
- [CONTRIBUTING](CONTRIBUTING.md)에 따라 최신 develop에서 작업별 Branch를 생성한다. main 및 develop 직접 Push를 금지한다. 최초 브랜치 등록 등 명시적으로 승인된 관리 작업만 예외다.
- 무단 Commit / Push / PR / Merge / Force Push를 금지한다. 이번 작업에서는 모두 실행하지 않는다.
- 무단 데이터 삭제·스키마 변경을 금지한다. 실제 데이터와 테스트 Fixture를 분리한다.
- [README](README.md)의 GitHub / Drive 저장 기준과 SSOT를 따른다. 출처·수집일·버전·이용권·정제 방법을 기록한다.
- 비밀정보·인증값을 파일·로그·응답에 노출하지 않고 [SECURITY](SECURITY.md)를 따른다.
- 승인 없는 라이브러리 설치, 외부 서비스 이용·활성화, 비용 발생, 공개·배포·Drive 업로드를 금지한다.
- 모든 코드·문서 변경과 이유를 [CHANGELOG](CHANGELOG.md)에 기록한다. 미실행 작업을 완료로 기록하지 않는다.
- 실제 테스트 명령과 결과를 기록한다. 상태는 `PASS / FAIL / PARTIAL / BLOCKED / NOT TESTED`를 사용하며 실행하지 않은 테스트를 성공으로 보고하지 않는다.

## 변경 기록 의무화

사람과 AI 모두 모든 Git 작업의 실제 수행 내용을 기록한다.

- DOCUMENTATION FIRST
- NO DOCUMENTATION, NO COMPLETION
- NO CHANGE DOCUMENTATION, NO COMMIT
- NO APPROVAL, NO PUSH
- NO REVIEW, NO MERGE

모든 Commit 전 VS Code Source Control의 Changes와 Git Diff에서 생성·수정·삭제 파일, 변경 이유·범위, 의도하지 않은 변경, 비밀정보, 팀원 영향을 확인한다. Changes는 영구 기록이 아니므로 구체적인 Commit 제목, 상세 설명, CHANGELOG를 모두 작성한다. 제목은 `<type>: <actual change summary>`이며 type은 feat / fix / docs / test / chore / refactor / security / perf를 사용한다. `update`, `changes`, `test`, `fix stuff`, `done`, `final` 같은 모호한 제목은 금지한다.

모든 Commit Description에 Task, Author, Date, Purpose, Changes, Verification, Impact, Pending을 작성한다. 실제 작업자·날짜·변경 이유·주요 파일·실행한 테스트와 결과·영향·미해결 사항을 기록한다. 미실행 테스트는 미실행으로 구분하고 인간 승인·검수를 AI가 대신 주장하지 않는다. 상세 양식과 절차는 [CONTRIBUTING](CONTRIBUTING.md)을 따른다.

모든 코드·문서 변경은 CHANGELOG의 Unreleased에 실제 변경과 이유를 기록한다. Added / Changed / Fixed / Removed / Security를 사용하고 기존 이력을 보존하며 승인 전 정식 Release를 생성하지 않는다. 변경 없는 조회는 CHANGELOG 수정이 필요 없다. 파일 변경 없는 브랜치 등록·권한 설정·배포 등은 작업일지에 기록한다.

Push 전 Branch·Remote·Commit Hash·제목·상세 설명·CHANGELOG·Working Tree·승인을 확인한다. Push 후 원격 Branch·Commit Hash·Upstream·성공 여부를 검증한다. 파일 변경 없는 Push는 기존 Commit 기록을 재사용하고 실제 결과를 작업일지에 남긴다.

PR에는 작업 ID·담당자·목적·실제 변경·주요 파일·변경 이유·테스트 방법과 결과·데이터 및 보안 영향·팀원 영향·CHANGELOG·미해결 사항·리뷰 요청을 포함한다. 일반 PR Base는 develop이며 작성자 외 최소 1명 교차 검수와 사람 승인 후 Merge한다.

주요 Git 작업 후 작업 ID·실제 날짜와 시간(시간대 포함)·작업자·내용·Branch·Commit Hash·PR URL·테스트 결과·승인 상태·오류 및 미해결 사항·다음 작업을 작업일지에 남긴다. 생성되지 않은 Commit이나 PR은 없음으로 기록한다. 작업일지는 승인된 팀 기록 위치를 사용하며 작업 보고서는 README의 Google Drive 기준을 따른다. 이번 QA 보고는 대화로 제공하고 Drive에는 업로드하지 않는다.

## Human Approval

승인된 로컬 작성·검증은 수행한다. 2026-12-14 최종 보완에서는 .gitignore, 지정 운영 문서 5개와 CHANGELOG 기록을 보완하고 .gitattributes 신규 생성만 허용한다. Stage·Branch 변경·그 밖의 신규 파일 생성은 하지 않는다. Commit / Push / PR / Merge는 DOMI 검토와 별도 승인 이후 진행한다. 데이터 삭제·스키마 변경·설치·외부 서비스·비용·공개·배포 등 추가 범위는 변경안과 영향을 제시하고 사전 사람 승인을 받는다. 승인 없는 Branch 삭제, Git 이력 재작성, API Contract 변경, GCP 설정도 금지한다. 타인의 역할·권한 및 계정·Organization 설정을 임의 변경하지 않는다.

PR은 작성자 외 팀원 최소 1명 리뷰와 사람 승인 후 병합한다. 승인 기록을 남기고 에이전트가 사람 승인을 대신 표시하지 않는다. GitHub Free Private 저장소에는 보호 브랜치·필수 PR 승인 강제 기능의 플랜 제약이 있다. 이 지침은 팀 운영 정책이며 기술적 보호 적용을 의미하지 않는다. [공식 지원 범위](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)를 참고한다.

## 완료 보고

실제 경로·브랜치·기준 Commit, 수행 내용, 생성 폴더, 생성·수정 파일과 목적, 전체 Tree, 작업 ID별 검증, 명령과 실제 결과, 보안 검증, Git status, main/develop 변경 여부, 미확인 사항·한계, 사용자 검토 사항, 다음 작업, Commit/Push/PR/Merge 실행 여부를 보고한다. GH 세부 항목 정의가 없다면 임의 확정하지 말고 임시 대응임을 명시한다.

## 최종 보완의 공통 파일 정책

비밀정보 전용 경로 정책에 더해 `.key`, `.pem`, `.p12`, `.pfx`, `.ppk`, `.jks`, `.keystore`를 제외한다. 공개 인증서 등 예외도 자동 허용하거나 강제 추가하지 않고 파일 내용·공개 권한 검토와 DOMI 승인을 받는다. `.gitignore`는 이미 추적된 비밀을 제거하지 않으며 모든 유출을 방지하지 않는다.

Repository Root의 `.gitattributes`를 공통 줄바꿈 기준으로 사용한다. 기본은 `text=auto`, 지정된 문서·소스·설정·`.sh`·`.ps1`은 LF, `.bat`·`.cmd`는 CRLF이며 지정된 이미지·PDF·압축·영상·DB·PBIX는 binary다. 바이너리 속성은 Git 추적 허가를 의미하지 않는다. 파일은 UTF-8로 작성하며 기존 파일을 일괄 변환하지 않는다. 속성 추가만으로 현재 작업 파일의 바이트나 인코딩이 자동 변경되지는 않는다. 향후 승인된 Stage/Checkout에서 줄바꿈이 정규화될 수 있으므로 Diff를 확인한다. Global/System Git 설정 변경과 `git add --renormalize`는 이번 범위에서 실행하지 않는다. macOS 실제 실행 검증은 NOT TESTED다.

검증은 `git check-ignore`와 `git check-attr`의 가상 경로를 우선 사용하며 실제 키·인증서·예제 데이터를 생성하지 않는다. 실제 Git Commit 작성자 설정과 AI 작업 지원 주체를 구분하여 보고하고 작성자 설정을 임의 변경하지 않는다.
