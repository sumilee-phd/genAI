# 자주 막히는 문제 (Troubleshooting)

실습 중 막히면 여기서 증상을 찾아보세요. 대부분 1분 안에 해결됩니다.
먼저 `python setup_check.py` 를 한 번 돌려 보는 것이 가장 빠릅니다.

---

## 1. `python: command not found` 또는 버전이 너무 낮음
- **macOS / Linux**: `python` 대신 `python3` 을 쓰세요. (`python3 setup_check.py`)
- **Windows**: `py setup_check.py` 또는 `python setup_check.py`. 안 되면
  [python.org](https://www.python.org/downloads/) 에서 다시 설치하되 **"Add Python to PATH"** 를 체크하세요.
- 버전 확인: `python --version` → 3.8 이상이어야 합니다.

## 2. `FileNotFoundError: app.log` / "파일을 찾을 수 없습니다"
- **실행 위치 문제**입니다. 이 책의 명령은 **저장소 루트**(README가 있는 폴더)에서 실행하는 것이 기준입니다.
  ```
  python ch12/parse_log.py ch12/app.log      # 루트에서
  ```
- 코드 실습 파일(`buggy_counter.py`, `solutions/*.py`)은 어느 폴더에서 실행해도 샘플을 스스로 찾습니다.
  그래도 안 되면 ZIP을 받을 때 폴더 구조가 깨졌을 수 있으니 `setup_check.py` 로 확인하세요.

## 3. errors.csv 와 errors_expected.csv 가 "달라" 보임
- 내용은 같은데 다르게 보인다면 **줄바꿈(CRLF vs LF)** 차이입니다. 오류가 아닙니다.
- 정확한 비교는 눈 대신 도구로 하세요:
  ```
  python verify.py
  ```
  `verify.py` 는 줄바꿈 차이를 무시하고 내용만 비교합니다.

## 4. 한글이 깨져 보임 (`���`)
- 코드는 모두 UTF-8로 파일을 엽니다(`encoding='utf-8'`). 보통은 **터미널/에디터 인코딩** 문제입니다.
- **Windows 터미널**에서 깨지면: `chcp 65001` 을 한 번 실행한 뒤 다시 실행해 보세요.
- VS Code에서 파일이 깨지면 오른쪽 아래 인코딩 표시를 눌러 **UTF-8** 로 다시 여세요.

## 5. `pip install` 이 안 됨 / google-genai 설치 실패
- 대부분의 실습은 **설치가 필요 없습니다**(표준 라이브러리만 사용). `google-genai` 는 **3장 실습 6**에서만 필요합니다.
- 설치는 이렇게:
  ```
  python -m pip install -r requirements.txt
  ```
- 회사망/프록시로 막히면, 3장 API 실습은 건너뛰고 나머지를 먼저 진행해도 됩니다.

## 6. 3장 API 호출에서 키 오류 / 인증 실패
- `GEMINI_API_KEY` 환경 변수가 등록됐는지 `setup_check.py` 로 확인하세요.
- **키를 코드에 직접 적지 마세요.** 환경 변수로만 등록합니다. (`.gitignore` 가 `.env` 를 막아 줍니다)
  - macOS/Linux: `export GEMINI_API_KEY="발급받은키"`
  - Windows(PowerShell): `setx GEMINI_API_KEY "발급받은키"` (새 터미널부터 적용)
- 모델 이름(`api_call.py` 의 `model=...`)은 AI Studio의 현재 사용 가능한 모델로 바꿔도 됩니다.

## 7. VS Code에서 중단점(F9)/디버그(F5)가 안 먹힘
- Python 확장이 설치됐는지, 오른쪽 아래에 **인터프리터**가 선택됐는지 확인하세요. (`Python: Select Interpreter`)
- 디버그 시작 시 "Python File" 구성을 고르세요.

## 8. `git` 명령이 없음 (7·8장)
- [git-scm.com](https://git-scm.com/) 에서 설치 후 `git --version` 으로 확인하세요.
- 8장 충돌 실습은 인터넷 없이 로컬에서만 진행됩니다. (`ch08/conflict_practice.md`)

---

여기에 없는 문제는 **GitHub Issues** 로 남겨 주세요. 같은 곳에서 막히는 독자에게 큰 도움이 됩니다.
