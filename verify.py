# -*- coding: utf-8 -*-
"""결과 확인 도구 (self-check) — 내 실습 결과가 정답과 맞는지 한 번에 확인합니다.

  python verify.py

확인 항목:
  - ch12 : parse_log.py 출력이 errors_expected.csv 와 같은가
  - ch09 : buggy_counter.py 를 고쳤는가 (정답: ERROR 6, CRITICAL 1)

줄바꿈(CRLF/LF) 차이는 무시하고 내용만 비교합니다.
어느 폴더에서 실행하든 동작합니다. 표준 라이브러리만 사용합니다.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent
PY = sys.executable  # 지금 verify.py를 실행한 그 파이썬으로 하위 스크립트도 실행


def normalize(text):
    return "\n".join(l.rstrip("\r\n") for l in text.splitlines()).strip()


def check_parse_log():
    """ch12/parse_log.py 를 실제로 실행해 errors_expected.csv 와 비교한다."""
    script = REPO / "ch12" / "parse_log.py"
    sample = REPO / "ch12" / "app.log"
    expected = REPO / "ch12" / "errors_expected.csv"
    if not all(p.exists() for p in (script, sample, expected)):
        return None, "ch12 파일 일부를 찾지 못했습니다."
    # parse_log.py 는 현재 폴더에 errors.csv 를 만든다 → 임시 폴더에서 실행해 저장소를 더럽히지 않는다.
    with tempfile.TemporaryDirectory() as tmp:
        proc = subprocess.run([PY, str(script), str(sample)], cwd=tmp,
                              capture_output=True, text=True)
        if proc.returncode != 0:
            return False, "parse_log.py 실행 중 오류:\n" + proc.stderr.strip()
        out = Path(tmp) / "errors.csv"
        if not out.exists():
            return False, "errors.csv 가 생성되지 않았습니다."
        got = normalize(out.read_text(encoding="utf-8"))
    want = normalize(expected.read_text(encoding="utf-8"))
    if got == want:
        return True, "parse_log 출력이 정답과 일치합니다 (7건)."
    return False, "parse_log 출력이 정답과 다릅니다. ch12 README의 실습 2를 다시 확인하세요."


def check_buggy_counter():
    """ch09/buggy_counter.py 를 실행해 집계가 바르게 고쳐졌는지 본다.
    버그가 남아 있으면 ERROR 12 / CRITICAL 2 (두 배)로 나온다."""
    script = REPO / "ch09" / "buggy_counter.py"
    if not script.exists():
        return None, "ch09/buggy_counter.py 를 찾지 못했습니다."
    proc = subprocess.run([PY, str(script)], cwd=str(REPO / "ch09"),
                          capture_output=True, text=True)
    if proc.returncode != 0:
        return False, "buggy_counter.py 실행 중 오류:\n" + proc.stderr.strip()
    counts = {}
    for m in re.finditer(r"(ERROR|CRITICAL)\s+(\d+)", proc.stdout):
        counts[m.group(1)] = int(m.group(2))
    if counts.get("ERROR") == 6 and counts.get("CRITICAL") == 1:
        return True, "buggy_counter 가 올바르게 고쳐졌습니다 (ERROR 6, CRITICAL 1)."
    if counts.get("ERROR") == 12 and counts.get("CRITICAL") == 2:
        return False, ("아직 두 배 버그가 남아 있습니다 (ERROR 12, CRITICAL 2). "
                       "ch09 실습 4 — load_lines 를 보세요. 정답은 solutions/ 에 있습니다.")
    return False, f"예상과 다른 출력입니다: {counts or proc.stdout.strip()}"


def main():
    print("=" * 52)
    print(" 결과 확인 (self-check)")
    print("=" * 52)
    checks = [("ch12 parse_log", check_parse_log),
              ("ch09 buggy_counter", check_buggy_counter)]
    passed = True
    for name, fn in checks:
        status, msg = fn()
        mark = {True: "[통과]", False: "[실패]", None: "[건너뜀]"}[status]
        print(f"\n{mark} {name}\n       {msg}")
        if status is False:
            passed = False
    print()
    print("모두 통과했습니다. 잘하셨어요!" if passed
          else "실패한 항목을 해결한 뒤 다시 'python verify.py' 를 실행하세요.")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
