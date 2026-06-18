# 9장 — VS Code와 익스텐션 활용

> 디버거가 없는 환경이라면: [Colab 노트북 `colab/ch09_debugging.ipynb`](../colab/README.md) — print 관찰로 같은 버그를 찾아 고치는 실습.

## 실습 목록

### 실습 1. 작업 환경 만들기
이 저장소 폴더를 VS Code로 열고 Python, GitLens, Markdown All in One, Gemini Code Assist를 설치합니다.
설치 수와 제작자를 확인하는 습관을 들이세요.

### 실습 2. 터미널에서 실행과 디버깅
`Ctrl+\``로 통합 터미널을 열어 `python ../scripts/parse_log.py ../ch12/app.log`를 실행하고,
parse_log.py에 중단점(F9)을 찍어 F5 → 변수 패널에서 rows가 채워지는 과정을 관찰하세요.

### 실습 3. AI 제안 검증
AI 코딩 보조가 제안한 함수 하나를 받아 ① 무엇을 하는지 설명을 적고 ② 테스트로 동작을 확인합니다.

### 실습 4. 중단점으로 버그 찾기 (교재 9.2절 워크플로)
`buggy_counter.py`는 집계가 **두 배**로 나옵니다.
1. count_levels 줄에 중단점(F9) → F5 실행
2. 변수 패널에서 lines 길이를 ch12/app.log의 실제 줄 수와 비교
3. F10으로 진행하며 값이 어긋나는 첫 지점을 찾기
4. 원인 줄을 찾으면, 그 관찰을 한 문장으로 적어 AI에게 수정을 요청

> 고쳤는지 확인: 저장소 루트에서 `python verify.py`. 정답은 `ERROR 6 / CRITICAL 1` 입니다.
> 다 풀었거나 막혔다면 `solutions/ch09_buggy_counter_fixed.py` 와 비교하세요.
> (참고: `buggy_counter.py` 의 '두 배' 집계는 의도된 버그이며, 경로는 어느 폴더에서 실행해도 동작하도록 손봐 두었습니다.)

## 결과 기록표
| 항목 | 기록 |
|---|---|
| buggy_counter의 원인 줄 |  |
| AI에게 준 관찰 문장 |  |
| 수정 후 ERROR/CRITICAL 개수 |  |

## 심화 과정 — 책 한 걸음 더

> 코드 실습 장입니다. [Colab 노트북](../colab/ch09_debugging.ipynb)·`solutions/ch09_buggy_counter_fixed.py`를 확장하세요.

1. **회귀 테스트 작성(TDD)** — 버그를 고친 뒤, `assert count_levels(load_lines('app.log')) == {'ERROR':6,'CRITICAL':1}` 같은 테스트를 `pytest`로 만드세요. 일부러 버그를 되살려 테스트가 **빨갛게 실패**하는지 확인합니다.
2. **조건부 중단점** — `parts[2]=='CRITICAL'`일 때만 멈추는 조건부 중단점(또는 로그포인트)을 걸어, 필요한 순간만 관찰하는 법을 익힙니다.
3. **AI 제안에 테스트 먼저** — AI에게 새 함수를 받기 전에 **기대 입출력 테스트부터** 작성하고, 받은 코드가 그 테스트를 통과하는지로 검증합니다.

**완료 기준:** 통과/실패를 모두 보여 주는 pytest 1개.

> 코드 활동 정답: 1번 회귀 테스트 → [`solutions/advanced/ch09_test_counter.py`](../solutions/advanced/README.md) (먼저 직접 만든 뒤 비교하세요).
