# -*- coding: utf-8 -*-
"""[12장 심화 정답] 헬스체크 추세 감지 — 연속 실패 N회 경고.

한 번의 점검 결과는 일시적 잡음일 수 있다. 실무에서 중요한 건 '추세'다.
이 모듈은 점검 결과를 누적해 같은 대상이 '연속으로' N회 실패하면 경고한다.
네트워크 없이 동작하도록, 입력은 점검 결과 리스트로 받는다.
(실제로는 scripts/health_check.py 의 결과를 매 회 append 해서 넘기면 된다.)

사용법:
  python ch12_health_trend.py     # 내장 예시로 시연
"""
from collections import defaultdict


def detect_consecutive_failures(history, threshold=3):
    """history: [(url, ok_bool), ...] 를 시간순으로. 같은 url이 연속 threshold회
    이상 실패하면 그 url과 연속 실패 수를 [(url, streak), ...] 로 반환."""
    streak = defaultdict(int)
    alerts = {}
    for url, ok in history:
        if ok:
            streak[url] = 0
        else:
            streak[url] += 1
            if streak[url] >= threshold:
                alerts[url] = streak[url]   # 최신 연속 실패 수로 갱신
    return sorted(alerts.items())


# (url, 성공여부) — 시간순. payment-api 가 후반에 연속 실패한다.
DEMO = [
    ("payment-api", True),  ("order-api", True),
    ("payment-api", False), ("order-api", True),
    ("payment-api", False), ("order-api", True),
    ("payment-api", False), ("order-api", True),   # payment-api 연속 3회 실패 → 경고
    ("payment-api", True),  ("order-api", True),    # 복구 → streak 리셋
]

if __name__ == "__main__":
    print("=== 헬스체크 추세 감지(연속 3회 실패 경고) ===")
    alerts = detect_consecutive_failures(DEMO, threshold=3)
    if alerts:
        for url, n in alerts:
            print(f"  [경고] {url} — 연속 {n}회 실패")
    else:
        print("  경고 없음")

    # 자기검증
    assert detect_consecutive_failures(DEMO, 3) == [("payment-api", 3)]
    assert detect_consecutive_failures([("a", True)] * 5, 3) == []   # 계속 성공 → 경고 없음
    assert detect_consecutive_failures([("a", False)] * 2, 3) == []  # 2회는 임계 미만
    print("\nself-check 통과: 연속 실패만 정확히 경고")
