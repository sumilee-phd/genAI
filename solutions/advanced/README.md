# solutions/advanced/ — 심화 활동 모범답안

각 장 README의 **「심화 과정」** 중 **코드로 푸는 활동**의 실행 가능한 모범답안입니다.
모두 표준 라이브러리만 쓰고, 끝에 `self-check`(assert)가 있어 **돌리면 정답인지 스스로 확인**됩니다.

> 먼저 직접 만들어 본 뒤 비교하세요. 정답을 베끼지 말고, 내 코드와 무엇이 달랐는지 한 줄로 적습니다.

| 파일 | 어느 장 심화인가 | 핵심 |
|---|---|---|
| `ch03_json_retry.py` | 3장 — 구조화 출력 | JSON 파싱 실패 시 자동 재요청하는 **검증 루프**(가짜 모델로 오프라인 시연, 실제 API 전환 주석 포함) |
| `ch07_danger_scan.py` | 7장 — 위험 명령 탐지 | 셸 명령에서 `rm -rf`·`chmod 777`·`curl\|sh` 등 위험 패턴 경고 |
| `ch09_test_counter.py` | 9장 — 회귀 테스트 | 버그 재발을 막는 **pytest**(설치 없이도 `python`으로 실행 가능) |
| `ch12_parse_log_pro.py` | 12장 — 파서 일반화 | **정규식** 파서 + `--level` 인자 + **MTTR 자동 계산** |
| `ch12_health_trend.py` | 12장 — 추세 감지 | 같은 대상이 **연속 N회 실패**하면 경고(네트워크 불필요) |

## 실행 (저장소 루트에서)

```
python solutions/advanced/ch03_json_retry.py
python solutions/advanced/ch07_danger_scan.py            # 또는 뒤에 검사할 명령
python solutions/advanced/ch09_test_counter.py           # pytest 있으면: pytest -v 그 파일
python solutions/advanced/ch12_parse_log_pro.py
python solutions/advanced/ch12_health_trend.py
```

모든 파일은 어느 폴더에서 실행해도 샘플(`ch12/app.log`)을 스스로 찾습니다.
`self-check 통과` 가 출력되면 의도대로 동작한 것입니다.
