# -*- coding: utf-8 -*-
"""[9장 심화 정답] 회귀 테스트(pytest).

버그를 고친 것에서 끝내지 않고, '다시는 그 버그가 돌아오지 못하도록' 테스트로 못박는다.

두 가지 방법으로 실행할 수 있다.
  1) pytest 설치 시:   pytest solutions/advanced/ch09_test_counter.py -v
  2) 설치 없이 바로:    python solutions/advanced/ch09_test_counter.py

테스트 대상: solutions/ch09_buggy_counter_fixed.py 의 load_lines / count_levels
샘플 데이터: ch12/app.log (정답 ERROR 6 / CRITICAL 1)
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]                      # solutions/advanced → solutions → repo
FIXED = HERE.parent / "ch09_buggy_counter_fixed.py"
LOG = REPO / "ch12" / "app.log"


def _load_fixed():
    spec = importlib.util.spec_from_file_location("fixed_counter", FIXED)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fixed = _load_fixed()


def test_no_duplication():
    """load_lines 가 줄을 두 배로 만들지 않아야 한다(버그 회귀 방지)."""
    raw = sum(1 for _ in open(LOG, encoding="utf-8"))
    assert len(fixed.load_lines(LOG)) <= raw


def test_counts_are_correct():
    """집계 정답: ERROR 6 / CRITICAL 1."""
    counts = fixed.count_levels(fixed.load_lines(LOG))
    assert counts == {"ERROR": 6, "CRITICAL": 1}


def test_reintroducing_bug_fails_detection():
    """일부러 버그를 되살리면 두 배가 되어 테스트가 잡아낸다는 것을 보인다."""
    def buggy_load(path):
        out = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    out.append(line)
                out.append(line)          # 되살린 버그
        return out
    counts = fixed.count_levels(buggy_load(LOG))
    assert counts == {"ERROR": 12, "CRITICAL": 2}   # 두 배 → 테스트가 차이를 감지


if __name__ == "__main__":
    # pytest 없이도 돌도록 한 간단 러너
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    passed = 0
    for t in tests:
        try:
            t()
            print(f"[통과] {t.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"[실패] {t.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} 통과")
