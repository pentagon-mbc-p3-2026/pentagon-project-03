# 팬타곤 데이터 품질 검수 도구

2026-12-16 · 팀 내부용 · V1.0과 12월 15일 시작코드 전용

1. VS Code에서 저장소 최상위 폴더를 연다. 검수 기준은 [DATA_QUALITY](DATA_QUALITY.md), 지표는 [FACT_CHECK](FACT_CHECK.md), 시험 결과는 [QA_REPORT](QA_REPORT.md)를 참고한다.
2. 팀 내부 자료인 통합본과 시작코드 ZIP은 저장소 바깥의 상위 폴더에 각각 ../V1.zip, ../START.zip으로 준비한다. 데이터와 ZIP을 Git에 추가하지 않는다.
3. VS Code 터미널에서 아래 명령을 한 줄씩 실행한다. Python 3.10 이상이 필요하다.

~~~powershell
python scripts/validate_data.py ../V1.zip
python scripts/fact_check.py ../V1.zip rated 17
python -m unittest discover -s tests
~~~

첫 명령은 검사에 성공하면 숫자 요약을 출력한다. 두 번째 명령은 기사에 쓸 숫자와 계산값을 대조한다. 세 번째 명령은 검사 로직 6개를 시험한다. 오류가 나면 그 상태에서 사용을 멈추고 ZIP 버전과 오류 항목을 확인한다.

## 선택 사항 · 시작코드 시험

Windows 환경에서 아래 명령은 선택 검수 전용 가상환경을 준비한다. 팀 환경에 설치하기 전 담당자와 협의한다. PowerShell 기준이다.

~~~powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install pandas==2.2.3 plotly==7.2.0
.venv\Scripts\python.exe scripts/check_start.py ../V1.zip ../START.zip
~~~

5회 JSON OK, PASS와 가격 미확인 14개가 예상된다. 새 임시 폴더에서만 수정안을 시험하고 끝나면 제거한다. 브라우저를 열거나 기존 팀 파일에 쓰지 않는다. ZIP을 다시 압축하면 내용이 같아도 해시가 달라져 중단될 수 있다. 이후 버전은 변경점을 검토한 뒤 별도 지원한다.
