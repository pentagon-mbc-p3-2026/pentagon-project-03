# 2026-12-23 KST · DEV-07 · ALIGN-01-RESET-01 · FIX1
05_FRONTEND_01 → BASECAMP #07 / 07_QA_TESTING / 01_GITHUB_MANAGEMENT_01

## 변경 범위
- PENTAGON_ALIGN01_R6_V2.html의 C08·CHOICE 공통 초기화 이벤트에서 filters.budget=filters.menu=true를 false로 변경했다. 두 체크박스가 해제되어 전체 12건을 표시한다. 첫 진입 11은 기존 동작을 유지한다.
- 인라인 스크립트 변경에 필요한 CSP SHA-256만 갱신했다. 원본과 그 밖의 HTML 내용, Adapter, 데이터, 디자인, 실행기는 그대로다.
- 기존 FE 시험이 Reset 11을 정상으로 잘못 판정했다. 해당 판정은 폐기하고 아래 시험으로 대체한다. 이전 기록은 동결 패키지에 보존한다.

## HTML SHA-256
- 동결본 a732bafe1002f42c09aa5e10b6808d1d95238380ff014635abb43bd44eb1d42d
- FIX1 f7071532f6c9526f2717dc13395e5444c61a49bde3cf8fe43433b71be26d363e

## 제한 재시험
Chromium 158 · 1440×880 · 모션 감소 · Python 로컬 실행기. 양쪽 화면에서 각각 예산·한국어 메뉴 00/10/01/11을 설정하고 12/6/7/4건과 상대 화면 및 복귀 상태를 대조한다. 각 조합에서 초기화를 누르고 현재 화면·상대 화면·복귀 화면 모두 00 및 12건인지 확인한다.

자체 시험 8/8 PASS. 수집된 오류 0건. QA/reset.log 참조. 별도 폴더에 RUN을 풀고 START.cmd 또는 python run.py로 실행한다. QA 패키지에서 Python Playwright와 CHROME_BIN 환경을 준비한 뒤 python test_reset.py로 재현할 수 있다. 재빌드는 빈 폴더에서 python patch.py <동결본 HTML 경로>로 수행한다. 기존 build.py만 다시 실행하면 구버전이 생성되므로 패치를 후속 적용한다.

독립 재시험 대기. CIN-ESC-01은 동결본 독립 QA PASS 기록 유지, 공식 종결은 BASECAMP 결정. Windows 실행기·전체 회귀 재시험은 이번 범위 밖이다. GitHub 통합·실데이터·배포 HOLD.
