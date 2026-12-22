# 시작코드 안전 실행 및 데이터 대조
기존 `scripts/check_start.py`를 대체하지 않는 별도 내부 QA 도구다. 승인된 V1.0 ZIP과 시작코드 ZIP만 사용하고 SHA-256이 다른 입력을 거부한다. 실제 데이터 및 결과 JSON은 Git에 넣지 않는다.

Python 3.10 이상을 대상으로 작성했다. Linux Python 3.12, pandas 2.2.3 및 Plotly 7.2.0에서 실행 검증했다. Windows Python 3.10 및 실제 Power BI·웹 통합은 별도 검증이 필요하다.

팀 내부 ZIP 두 개를 저장소 바깥에 배치한 뒤 이미 승인된 검수 환경에서 실행한다. 다음 명령은 기존 경로에 결과를 덮어쓰지 않는다. 새 결과가 필요한 경우 새 폴더명을 지정한다.

```powershell
python scripts/check_start_atomic.py ../START.zip ../V1.zip ../qa-result
python scripts/compare_start_values.py ../V1.zip ../qa-result
python tests/check_start_atomic_inputs.py ../START.zip ../V1.zip
```

- 5장만 시험하려면 첫 명령 끝에 `--chapters ch5`를 추가한다. 다섯 장 대조 도구는 모든 장이 있는 결과를 요구한다.
- 장별 실행이 실패하거나 예상 필드가 다르면 새 결과 폴더가 생기지 않는다. 기존 결과 폴더는 동결한다.
- 전체 5장 원본 CSV 대조 및 회귀시험 4개 PASS. 실제 운영 코드, 웹 UI, 데이터 계약 변경 또는 공개 여부는 시험 범위에 포함되지 않는다.
- 내부 상세 표본에서 연도 미확인, 가격 미확인 및 리뷰 분모 조건에 따라 장별 표본이 다르다. 샘플 출력은 확정 전체 모집단, 기사 수치, 공개용 데이터가 아니다. Power BI와 서비스 전환 시 승인된 동일 데이터 버전·기준·분모를 대조한다.
