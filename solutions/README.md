# solutions/ — 코드 실습 정답·해설

> **먼저 스스로 푸세요.** 정답을 바로 보면 실습의 핵심인 *관찰 → 가설 → 검증*의 근육이 자라지 않습니다.
> 막혔을 때, 또는 다 푼 뒤 비교할 때만 여세요. 이 책의 원칙: **AI가 초안을 만들고, 개발자가 검증한다.**

| 파일 | 어떤 실습의 정답인가 | 핵심 |
|---|---|---|
| `ch07_log_top3.py` | 7장 실습 4 [7-4b] — 분석을 스크립트로 | 메시지별 ERROR 횟수 상위 N개를 CSV로, 예외 처리 포함 |
| `ch09_buggy_counter_fixed.py` | 9장 실습 4 — 두 배 버그 수정 | `load_lines`의 잘못된 한 줄을 제거 |
| `ch12_parse_log_robust.py` | 12장 실습 2 — 예외 처리 추가 | 파일 없음·빈 파일을 친절한 메시지로 처리 |

## 실행 방법 (어느 폴더에서든 동작)

```
python solutions/ch07_log_top3.py            # 기본 입력: ch12/app.log
python solutions/ch09_buggy_counter_fixed.py # 정답: ERROR 6, CRITICAL 1
python solutions/ch12_parse_log_robust.py    # 없는 파일/빈 파일로도 시험해 보세요
```

## 정답을 본 뒤 할 일

정답을 그대로 베끼지 말고, **내 코드와 무엇이 달랐는지 한 줄로** 적어 보세요.
그 한 줄이 다음 장에서 같은 실수를 막아 줍니다.
