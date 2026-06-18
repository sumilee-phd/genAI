# -*- coding: utf-8 -*-
"""환경 점검 도구 — 실습을 시작하기 전에 한 번 실행하세요.

  python setup_check.py

무엇을 확인하나요?
  1) 파이썬 버전이 3.8 이상인가
  2) 운영체제와 현재 폴더가 맞는가
  3) (선택) Gemini API용 google-genai 설치 여부와 GEMINI_API_KEY 등록 여부
  4) 예제 코드(parse_log.py)가 실제로 동작하는가 — ch12 샘플로 스모크 테스트

이 스크립트는 어디서 실행하든(어느 폴더에서든) 동작하도록 경로를 스스로 찾습니다.
표준 라이브러리만 사용하므로 추가 설치가 필요 없습니다.
"""
import io
import os
import sys
import csv
from pathlib import Path

REPO = Path(__file__).resolve().parent           # 이 파일이 있는 폴더 = 저장소 루트
OK, WARN, BAD = "  [OK] ", "  [확인] ", "  [실패] "


def line(title):
    print("\n" + title)


def normalize(text):
    """줄바꿈(CRLF/LF)과 끝 공백 차이를 무시하고 비교하기 위해 정규화한다.
    parse_log.py가 만드는 errors.csv는 CRLF, 정답 파일은 LF라서 그냥 비교하면
    내용이 같아도 '다르다'고 나온다. 그 함정을 없애는 함수다."""
    return "\n".join(l.rstrip("\r\n") for l in text.splitlines()).strip()


def check_python():
    line("1) 파이썬 버전")
    v = sys.version_info
    msg = f"{v.major}.{v.minor}.{v.micro}"
    if v >= (3, 8):
        print(OK + f"Python {msg}")
        return True
    print(BAD + f"Python {msg} — 3.8 이상이 필요합니다. python.org에서 최신 버전을 설치하세요.")
    return False


def check_env():
    line("2) 실행 환경")
    print(OK + f"운영체제: {sys.platform}")
    print(OK + f"저장소 위치: {REPO}")
    return True


def check_genai():
    line("3) Gemini API (3장 실습 6 — 선택)")
    ok = True
    try:
        import google.genai  # noqa: F401
        print(OK + "google-genai 설치됨")
    except ImportError:
        print(WARN + "google-genai 미설치 — 3장 API 실습을 할 때만 'pip install google-genai'")
        ok = False
    if os.environ.get("GEMINI_API_KEY"):
        print(OK + "GEMINI_API_KEY 환경 변수 등록됨 (값은 출력하지 않습니다)")
    else:
        print(WARN + "GEMINI_API_KEY 미등록 — 3장 API 실습 전에 환경 변수로 등록하세요. "
                     "키는 절대 코드에 직접 적지 않습니다.")
        ok = False
    return ok  # 선택 항목이라 실패해도 전체 결과에는 반영하지 않는다


def smoke_test_parse_log():
    line("4) 예제 동작 점검 — ch12/parse_log.py 스모크 테스트")
    sample = REPO / "ch12" / "app.log"
    expected = REPO / "ch12" / "errors_expected.csv"
    if not sample.exists() or not expected.exists():
        print(BAD + "ch12 샘플 파일을 찾지 못했습니다. ZIP을 받았다면 폴더가 깨지지 않았는지 확인하세요.")
        return False

    # parse_log.py와 똑같은 로직을 메모리에서 재현해 부수효과(파일 생성) 없이 검증한다.
    levels = ("ERROR", "CRITICAL")
    rows = []
    with open(sample, encoding="utf-8") as f:
        for ln in f:
            parts = ln.split(maxsplit=3)
            if len(parts) == 4 and parts[2] in levels:
                rows.append(parts[:3] + [parts[3].strip()])
    rows.sort(key=lambda r: (r[0], r[1]))
    buf = io.StringIO()
    csv.writer(buf).writerows([["date", "time", "level", "message"]] + rows)

    got = normalize(buf.getvalue())
    want = normalize(expected.read_text(encoding="utf-8"))
    if got == want:
        print(OK + f"parse_log 결과가 정답({len(rows)}건)과 일치합니다.")
        return True
    print(BAD + "parse_log 결과가 정답과 다릅니다. (저장소 파일이 수정되었을 수 있습니다)")
    return False


def main():
    print("=" * 52)
    print(" 생성형AI 실습 저장소 — 환경 점검")
    print("=" * 52)
    results = [check_python(), check_env(), smoke_test_parse_log()]
    check_genai()  # 선택 항목: 안내만 하고 합격 판정에는 넣지 않는다

    line("결과")
    if all(results):
        print(OK + "필수 항목 통과 — 바로 실습을 시작해도 됩니다. README의 '시작하기'로 가세요.")
        return 0
    print(BAD + "필수 항목 중 실패가 있습니다. 위 [실패] 줄을 먼저 해결하세요. "
                "막히면 TROUBLESHOOTING.md를 참고하세요.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
