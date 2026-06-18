# -*- coding: utf-8 -*-
"""[12장 심화 정답] 일반화한 로그 파서 + MTTR 자동 계산.

기본 파서(ch12/parse_log.py)는 '공백 4분할'에 의존해 형식이 조금만 달라도 깨진다.
여기서는 정규식으로 바꿔 여분 공백·메시지 안의 공백에도 견디게 하고,
  - 레벨 필터를 인자(--level)로 받고
  - 첫 ERROR부터 복구까지의 MTTR(평균 복구 시간)을 자동 계산한다.

사용법:
  python ch12_parse_log_pro.py                       # 기본 샘플(ch12/app.log)
  python ch12_parse_log_pro.py 다른로그.log --level WARN ERROR CRITICAL
"""
import argparse
import re
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DEFAULT_LOG = REPO / "ch12" / "app.log"

# 날짜 시간 레벨 메시지 — 공백은 \s+ 로 흡수, 메시지는 끝까지(.*)
LINE = re.compile(r"^(?P<date>\d{4}-\d{2}-\d{2})\s+(?P<time>\d{2}:\d{2}:\d{2})\s+"
                  r"(?P<level>[A-Z]+)\s+(?P<msg>.*)$")
# 복구로 간주할 신호(필요시 팀 규칙으로 조정)
RECOVERY_MARKERS = ("트래픽 재개", "전 서비스 정상", "재설정 완료")


def parse(path, levels):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = LINE.match(line.strip())
            if m and m["level"] in levels:
                rows.append((m["date"], m["time"], m["level"], m["msg"].strip()))
    rows.sort(key=lambda r: (r[0], r[1]))
    return rows


def compute_mttr(path):
    """첫 ERROR 시각 → 첫 복구 신호 시각의 차이를 초로 반환. (없으면 None)"""
    first_error = None
    recovery = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = LINE.match(line.strip())
            if not m:
                continue
            ts = datetime.strptime(f"{m['date']} {m['time']}", "%Y-%m-%d %H:%M:%S")
            if first_error is None and m["level"] == "ERROR":
                first_error = ts
            if first_error and recovery is None and any(k in m["msg"] for k in RECOVERY_MARKERS):
                recovery = ts
    if first_error and recovery:
        return first_error, recovery, int((recovery - first_error).total_seconds())
    return first_error, recovery, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log", nargs="?", default=str(DEFAULT_LOG))
    ap.add_argument("--level", nargs="+", default=["ERROR", "CRITICAL"])
    args = ap.parse_args()

    rows = parse(args.log, set(args.level))
    print(f"필터 레벨 {args.level} → {len(rows)}건")
    for r in rows:
        print(" ", *r)

    first_error, recovery, mttr = compute_mttr(args.log)
    print("\n[MTTR]")
    print("  첫 ERROR :", first_error)
    print("  복구 신호:", recovery)
    if mttr is not None:
        mins = mttr // 60
        print(f"  복구 소요: {mttr}초 (약 {mins}분)")
        print(f"  제안: 알림 임계값을 복구 시간의 절반({mttr // 2}초) 무응답으로 설정 검토")
    else:
        print("  복구 신호를 찾지 못했습니다(아직 진행 중이거나 마커가 다름).")
    return rows, mttr


if __name__ == "__main__":
    rows, mttr = main()
    # 자기검증: 기본 샘플에서 7건, MTTR이 양수로 계산되어야 한다.
    assert len(rows) == 7, f"기대 7건, 실제 {len(rows)}건"
    assert mttr and mttr > 0, "MTTR이 계산되어야 함"
    print("\nself-check 통과: 7건 + MTTR 계산 정상")
