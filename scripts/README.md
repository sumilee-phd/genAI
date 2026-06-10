# scripts/ — 자동화 스크립트

| 파일 | 설명 | 사용 장 |
|---|---|---|
| `parse_log.py` | 로그에서 ERROR 이상만 추출해 CSV 저장 (교재 12.4절 코드) | 7, 12, 13장 |
| `health_check.py` | URL 목록의 상태 코드·응답 시간 점검 | 12, 13장 |

```
python parse_log.py ../ch12/app.log
python health_check.py
```

두 스크립트 모두 표준 라이브러리만 사용합니다.
실행 전에 코드를 한 번 읽어 보세요. 무엇을 하는지 읽고 실행하는 습관이 교재 7장의 핵심입니다.
