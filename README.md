# pentagon-project-03
TEAM PENTAGON | MBC AI Data Journalism Project 03 | Steam Data Analytics &amp; Interactive News Platform

## 프로젝트 소개

**게임은 많아졌는데, 우리의 선택권도 넓어졌을까?**

Steam 데이터로 살펴보는 게임 시장 변화와 한국 소비자의 선택 환경.
공급 다양성, 경제적 접근성, 언어 접근성, 이용자 평가 정보를 분석하는 공익적 인터랙티브 데이터 저널리즘 웹 서비스다. 단순 게임 추천·순위 사이트가 아니며 분석 결과와 뉴스 결론은 검증된 데이터에 근거하고 사전에 확정하지 않는다.

## 팀과 일정

| 이름 | 역할 |
| --- | --- |
| 박찬흠 | Team Leader / Data |
| 김태윤 | Analytics |
| 김형석(DOMI) | Development |
| 정세윤 | News Content |
| 이진욱 | News Content |
| 강사님 | Instructor / Reviewer |

총 6명. 수행 기간 2026-12-14 ~ 2026-12-29, 총 수행시간 72시간. 예비 발표 2026-12-24, 최종 발표 2026-12-29.

## 개발 환경과 Clone

- Organization: <https://github.com/pentagon-mbc-p3-2026>
- Repository: <https://github.com/pentagon-mbc-p3-2026/pentagon-project-03>
- GitHub Organization 및 Private Repository 구축 완료. GitHub Free 사용과 Private 설정은 DOMI 확인 정보이며, 이번 문서 QA에서 계정·Organization 설정을 독립 검증하지 않았다.
- DOMI 공식 경로: `C:\WORKSPACE\MBC AI 데이터 저널리즘 PROJECT3\pentagon-project-03`
- Windows PowerShell / Git 기준. 기술 스택과 버전은 **TBD**이며 Python, JavaScript, React, SQLite는 확정되지 않았다.

Git과 저장소 접근 권한·인증이 준비된 신규 환경에서만 다음을 실행한다. 이미 Clone한 환경에서는 재실행하지 않는다. 팀원의 로컬 경로는 개인 환경에 맞추되 WORKSPACE 내부를 사용한다. `C:\Users\EZ`에서는 프로젝트 생성·Clone·개발·테스트를 하지 않는다.

```powershell
Set-Location 'C:\WORKSPACE\MBC AI 데이터 저널리즘 PROJECT3'
git clone https://github.com/pentagon-mbc-p3-2026/pentagon-project-03.git
Set-Location '.\pentagon-project-03'
git status
```

예상 결과: 저장소 폴더가 생성되고 기본 브랜치와 깨끗한 작업 트리가 표시된다. 인증 실패 시 담당자에게 권한을 확인한다. Token을 명령어에 직접 넣지 않는다.

팀 공통 작업 기준은 Git Repository Root다. DOMI의 절대 경로는 다른 팀원에게 강제하지 않으며 Windows/macOS별 WORKSPACE를 사용한다. OS 사용자 설정·인증 저장소는 프로젝트 작업 경로와 구분한다. 상세 금지 범위와 UTF-8·줄바꿈·대소문자 주의사항은 [CONTRIBUTING](CONTRIBUTING.md)을 따른다.

## Repository 구조

```text
pentagon-project-03/
├── .github/
│   ├── workflows/.gitkeep
│   └── pull_request_template.md
├── frontend/.gitkeep
├── backend/.gitkeep
├── database/.gitkeep
├── analysis/.gitkeep
├── content/.gitkeep
├── tests/.gitkeep
├── scripts/.gitkeep
├── docs/.gitkeep
├── .env.example
├── .gitignore
├── .gitattributes
├── AGENTS.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SECURITY.md
└── README.md
```

frontend는 웹, backend는 서버, database는 스키마, analysis는 분석 코드, content는 뉴스 콘텐츠, tests는 테스트, scripts는 보조 도구, docs는 개발 문서 영역이다. 현재는 빈 폴더 자리표시자이며 workflows도 활성화하지 않는다.

## 브랜치 운영

`main`은 검증된 안정 버전, `develop`은 통합 개발·검수용이다. 일반 작업은 최신 develop에서 작업별 브랜치를 만들고 develop 대상 PR을 작성한다. 작성자 외 최소 1명 리뷰와 사람 승인 후 Merge한다. 안정 버전은 검수된 develop → main PR로 반영한다. main 및 develop 직접 Push는 금지한다. Force Push를 금지한다.

이는 팀 운영 정책이다. GitHub Free Private 저장소에는 보호 브랜치·필수 PR 승인 강제 기능의 플랜 제약이 있으며 기술적 보호를 설정했다는 뜻이 아니다. [GitHub 공식 지원 범위](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)를 참고한다.

## 데이터 관리와 보안

| 위치 | 저장 자료 |
| --- | --- |
| GitHub | 소스코드, 개발 문서, DB 스키마, API 명세, 테스트 코드, 승인된 경량 데이터, 승인된 웹 리소스 |
| Google Drive | 원본 Steam 데이터, 대용량 정제 데이터, Power BI 파일, AI 뉴스 영상, 뉴스저널 PDF, 작업 보고서, 최종 제출자료 |

- [팀 공동 Google Drive](https://drive.google.com/drive/folders/1P2kGxzzh-9I9CS__qsAJqKxvX-pKflIw)
- [DOMI 개인 작업 Google Drive](https://drive.google.com/drive/folders/1xBgKidvvJTiblOrt3XETXiT5lAqBp1gD)

공통 데이터셋, 데이터 사전, 분석표를 각 업무 영역의 SSOT(단일 기준 자료)로 사용한다. 원본 데이터의 이용권·공개 가능 여부 확인 없이 GitHub에 등록하지 않는다. 출처 URL·수집일·데이터 버전·이용 조건·정제 과정·한계를 기록한다. 실제 데이터와 승인된 테스트 Fixture를 분리한다.

원본·대용량 자료는 `data/raw/`, `data/large/`, `data/processed/large/`, `artifacts/` 등 제외 경로를 사용한다. 비밀정보는 `.env` 또는 `secrets/`, `credentials/` 등 전용 경로로 관리한다. 이 경로는 정책 예시이며 현재 생성하지 않는다. `.gitignore`가 허용하는 파일도 업로드 승인이 필요하다. 비공개 저장소라도 인증정보·개인정보를 올리지 않으며 무단 공개·배포·Drive 업로드를 금지한다.

## 현재 상태와 승인 절차

2026-12-14 기준 초기 Repository 구축은 [PR #1](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/1)을 통해 develop에 통합되었다.

- Merge Commit: `fc6fe77f4ca0ab94c493a9ab35a8a26d252bffc5`.
- 병합 시각: 2026-12-14 18:10:35 KST.
- 이전 통합 검증: 2026-12-14 18:18:22 KST, 초기 구축 파일 18개 통합 **PASS**.
- 전체 GitHub 공동 개발 환경: **PARTIAL**. 팀원별 공동 개발 시험과 강사님 권한 검증이 남아 있다.

병합 SHA와 초기 구축 Commit 포함 여부는 Git 이력과 대조한다. 위 통합 검증 시각·결과는 DOMI가 확인한 이전 검증 기록이며 이번 문서 QA의 신규 시험 결과와 구분한다. 박찬흠 팀장 승인 및 GitHub Comment 기록은 DOMI 제공 정보다. 정식 **APPROVED Review 이벤트는 독립 검증하지 않았다**.

애플리케이션·예제 데이터는 없다. 기술 스택, 설치·실행 방법, 자동 테스트, DB·API는 **TBD / 예정**이다. 앱 테스트는 **NOT TESTED**이며 문서·ignore 규칙 검증과 구분한다.

배포는 예정이며 GCP Cloud Run이 우선 후보이다. LOCAL / STAGING / PRODUCTION 분리를 고려한다. GCP 프로젝트·서비스·결제, Dockerfile, CI/CD 및 배포 환경은 구축 완료 상태가 아니다. 생성·활성화·외부 공개·실제 배포는 관련 담당자와 협의하고 사전 승인을 받아 진행한다.

권한 목표: DOMI Organization Owner / Repository Admin, 팀원 4명 Repository Write, 강사님 Repository Read. 5명 초대 발송 및 이전 화면에서 팀원 4명의 Write 설정을 확인했다는 내용은 DOMI 제공 정보다. 실제 팀원별 접근·공동 개발 시험과 강사님 권한은 미검증이다. SECURITY.md의 초기 권한 확인 대기 기록과 현재 확인 범위를 구분한다. Owner 2FA 개선은 사용자 결정으로 보류 상태다. 계정·Organization 설정과 팀원 역할·권한을 임의 변경하지 않는다.

팀원은 자신의 담당 업무와 합의된 범위에서 작업 Branch를 자율 생성·관리하며 개인별 고정 Branch를 강제하지 않는다. 담당 업무의 일상적인 AI 구현, Stage, Commit, Push는 해당 업무 담당자의 유효한 승인 범위를 따른다. 이미 승인된 범위는 유지하되 범위를 벗어나는 작업은 실행 전에 확인한다. 공통 DB Schema, API Contract, 다른 팀원의 작업, 신규 의존성, 권한, 외부 공개, 비용 및 배포는 관련 담당자와 별도로 협의하고 승인받는다. 데이터 삭제 및 외부 서비스 이용도 사전 승인이 필요하다. 개별 작업의 ID·Branch·기준 SHA·허용 범위·완료 기준을 확인하며 파일 수정 승인을 Stage / Commit / Push / PR / Merge 승인으로 확대하지 않는다. 상세 절차는 [CONTRIBUTING](CONTRIBUTING.md)을 따른다.

## 변경 기록 의무화

사람과 AI 모두 모든 Git 작업의 실제 수행 내용을 기록한다.

- DOCUMENTATION FIRST
- NO DOCUMENTATION, NO COMPLETION
- NO CHANGE DOCUMENTATION, NO COMMIT
- NO APPROVAL, NO PUSH
- NO REVIEW, NO MERGE

모든 Commit 전 VS Code Source Control의 Changes와 Git Diff에서 생성·수정·삭제 파일, 변경 이유·범위, 의도하지 않은 변경, 비밀정보, 팀원 영향을 확인한다. Changes는 영구 기록이 아니므로 구체적인 Commit 제목, 상세 설명, CHANGELOG를 모두 작성한다. 제목은 `<type>: <actual change summary>`이며 type은 feat / fix / docs / test / chore / refactor / security / perf를 사용한다. `update`, `changes`, `test`, `fix stuff`, `done`, `final` 같은 모호한 제목은 금지한다.

모든 Commit Description에 Task, Author, Date, AI Assistance, Human Approval, Purpose, Changes, Verification, Impact, Pending을 작성한다. 실제 작업자·날짜·변경 이유·주요 파일·실행한 테스트와 결과·영향·미해결 사항을 기록한다. 미실행 테스트는 미실행으로 구분하고 인간 승인·검수를 AI가 대신 주장하지 않는다. 상세 양식과 절차는 [CONTRIBUTING](CONTRIBUTING.md)을 따른다.

모든 코드·문서 변경은 CHANGELOG의 Unreleased에 실제 변경과 이유를 기록한다. Added / Changed / Fixed / Removed / Security를 사용하고 기존 이력을 보존하며 승인 전 정식 Release를 생성하지 않는다. 변경 없는 조회는 CHANGELOG 수정이 필요 없다. 파일 변경 없는 브랜치 등록·권한 설정·배포 등은 작업일지에 기록한다.

Push 전 Branch·Remote·Commit Hash·제목·상세 설명·CHANGELOG·Working Tree·승인을 확인한다. Push 후 원격 Branch·Commit Hash·Upstream·성공 여부를 검증한다. 파일 변경 없는 Push는 기존 Commit 기록을 재사용하고 실제 결과를 작업일지에 남긴다.

PR에는 작업 ID·담당자·목적·실제 변경·주요 파일·변경 이유·테스트 방법과 결과·데이터 및 보안 영향·팀원 영향·CHANGELOG·미해결 사항·리뷰 요청을 포함한다. 일반 PR Base는 develop이며 작성자 외 최소 1명 교차 검수와 사람 승인 후 Merge한다.

주요 Git 작업 후 작업 ID·실제 날짜와 시간(시간대 포함)·작업자·내용·Branch·Commit Hash·PR URL·테스트 결과·승인 상태·오류 및 미해결 사항·다음 작업을 작업일지에 남긴다. 생성되지 않은 Commit이나 PR은 없음으로 기록한다. 작업일지는 승인된 팀 기록 위치를 사용하며 작업 보고서는 README의 Google Drive 기준을 따른다. 보고와 외부 기록의 위치·권한은 개별 작업의 승인 범위를 따른다.

## 공통 운영 문서

- [AI 작업 지침](AGENTS.md)
- [공동 개발 절차](CONTRIBUTING.md)
- [변경 이력](CHANGELOG.md)
- [보안 정책](SECURITY.md)
- [PR 템플릿](.github/pull_request_template.md)
- [환경변수 예제](.env.example)

## 줄바꿈과 비밀정보 파일 정책

Repository Root의 `.gitattributes`를 공통 줄바꿈 기준으로 사용한다. 기본은 `text=auto`, 지정된 문서·소스·설정·`.sh`·`.ps1`은 LF, `.bat`·`.cmd`는 CRLF이며 지정된 이미지·PDF·압축·영상·DB·PBIX는 binary다. 바이너리 속성은 Git 추적 허가를 의미하지 않는다. 파일은 UTF-8로 작성하며 기존 파일을 일괄 변환하지 않는다. 속성 추가만으로 현재 작업 파일의 바이트나 인코딩이 자동 변경되지는 않는다. 향후 승인된 Stage/Checkout에서 줄바꿈이 정규화될 수 있으므로 Diff를 확인한다. Global/System Git 설정 변경과 `git add --renormalize`는 별도 승인 없이 실행하지 않는다. macOS 실제 실행 검증을 하지 않았다면 NOT TESTED로 기록한다.

비밀정보 전용 경로 정책에 더해 `.key`, `.pem`, `.p12`, `.pfx`, `.ppk`, `.jks`, `.keystore`를 제외한다. 공개 인증서 등 예외도 자동 허용하거나 강제 추가하지 않고 파일 내용·공개 권한 검토와 DOMI 승인을 받는다. `.gitignore`는 이미 추적된 비밀을 제거하지 않으며 모든 유출을 방지하지 않는다.

정확한 파일별 규칙은 [.gitattributes](.gitattributes)와 [.gitignore](.gitignore)를 따른다.
