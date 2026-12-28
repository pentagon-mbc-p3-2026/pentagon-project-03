# 02 웹기사 연동 점검 도구

기존 웹 앱과 분리된 로컬 검수용 예제입니다. 운영 데이터나 공개 승인 상태를 변경하지 않습니다.

1. 팀 전달본을 저장소 밖에 풀고 그 폴더에서 실행합니다. 이 코드를 따로 가져왔다면 같은 구조로 data/ 및 news/를 준비합니다. 내부 자료를 저장소에 추가하지 마세요.
2. Node.js 26 및 Python 3.10에서 아래 명령을 순서대로 실행합니다.

```powershell
node test_adapter.mjs data/R18_INTERNAL_REVIEW.json
python verify_review.py data/R18_INTERNAL_REVIEW.json
python -m http.server 8765 --bind 127.0.0.1
```

브라우저에서 http://127.0.0.1:8765/ 를 엽니다. 종료는 Ctrl+C입니다.
검증 파일은 원래 바이트 그대로 둡니다. 파일이 다르면 로딩을 중단하며 예제 데이터로 대체하지 않습니다.
connect.mjs의 readR18과 selectFilter로 네 조건을 대조합니다. news/ 안의 Article.html, Article.pdf, Journal.pdf를 함께 유지합니다.

운영판은 별도 확인합니다. PC와 모바일에서 각각 전체, 가격, 두 조건, 메뉴, 초기화, 기사, 기사 PDF, 저널 PDF를 확인하고 접속 주소와 반영 버전을 기록합니다. 390×844에서도 두 버튼을 개별 확인합니다.
