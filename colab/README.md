# colab/ — 설치 없이 바로 실행하는 실습 노트북

이 책에서 **실제로 코드를 실행하는 장**만 골라 Google Colab 노트북으로 옮겼습니다.
아래 배지를 누르면 브라우저에서 바로 열려 **설치도, 저장소 클론도 필요 없이** 실습할 수 있습니다.
(각 노트북은 첫 셀에서 샘플 데이터를 직접 만들어 쓰므로 그 자체로 자기완결입니다.)

| 장 | 노트북 | 무엇을 하나 | 바로 열기 |
|---|---|---|---|
| 3장 | `ch03_gemini_api.ipynb` | Gemini API 첫 호출, Temperature 비교 (API 키 필요) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sumilee-pcu/genAI/blob/main/colab/ch03_gemini_api.ipynb) |
| 7장 | `ch07_log_analysis.ipynb` | 에이전트 워크플로 한 사이클 — 로그 분석을 스크립트로 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sumilee-pcu/genAI/blob/main/colab/ch07_log_analysis.ipynb) |
| 9장 | `ch09_debugging.ipynb` | 관찰로 버그 찾기 (집계 두 배 문제) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sumilee-pcu/genAI/blob/main/colab/ch09_debugging.ipynb) |
| 12장 | `ch12_log_parsing.ipynb` | 로그 파싱·정답 비교·예외 처리 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sumilee-pcu/genAI/blob/main/colab/ch12_log_parsing.ipynb) |
| 13장 | `ch13_project.ipynb` | 종합 프로젝트 — 분석→요약→보고서 골격 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sumilee-pcu/genAI/blob/main/colab/ch13_project.ipynb) |

> 배지 링크는 이 저장소가 GitHub에 올라가 있어야 동작합니다. (`main` 브랜치 기준)

## 코랩으로 옮긴 장 / 옮기지 않은 장

- **코랩으로 옮긴 장 (코드 실행):** 3·7·9·12·13장 — 파이썬 코드를 직접 돌려 결과를 확인하는 실습.
- **옮기지 않은 장 (웹 도구·개념):** 1·2·4·5·6·8·10·11장 — Gemini·NotebookLM·Canvas·이미지 생성·GitHub·Opal·Stitch 처럼
  **각 웹 서비스에서 직접 해야 하는 실습**이라 노트북으로 옮길 코드가 없습니다. 이 장들은 장별 README와 워크북을 그대로 따르세요.

## 노트북 사용 팁

- 셀을 위에서부터 차례로 실행하세요. (Colab: `Shift+Enter`, 또는 [런타임]→[모두 실행])
- 곳곳의 **`# TODO`** 와 **'직접 해보기'** 는 먼저 스스로 채운 뒤 아래 정답/`self-check` 셀로 확인하라는 표시입니다.
- `assert ... self-check 통과` 가 보이면 결과가 정답과 일치한다는 뜻입니다.
- **3장 노트북은 API 키가 필요합니다.** 키는 입력창(또는 Colab 보안 비밀)으로만 넣고, 코드에 직접 적지 마세요.
  노트북을 공유하기 전 키 입력 셀의 출력을 지우세요.

## 로컬에서 하고 싶다면

노트북 대신 같은 실습을 로컬 `.py` 로도 할 수 있습니다. 저장소 루트의 README와 `solutions/` 를 보세요.
이 노트북들의 모범 답안은 `solutions/ch07_log_top3.py`, `solutions/ch09_buggy_counter_fixed.py`,
`solutions/ch12_parse_log_robust.py` 와 같은 내용입니다.
