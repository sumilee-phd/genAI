# -*- coding: utf-8 -*-
"""[7장 실습 4 정답 / 프롬프트 7-4b] 에이전트가 만든 분석을 '스크립트'로 옮긴 예.

프롬프트 [7-4a]: app.log 에서 ERROR 줄의 가장 잦은 메시지 3가지와 횟수
프롬프트 [7-4b]: 그 분석을 파이썬 스크립트로. 입력은 로그 파일 경로,
               출력은 메시지별 횟수 상위 N개를 담은 CSV. 외부 라이브러리 없이,
               파일이 없을 때의 예외 처리 포함.

핵심 습관(교재 7장): AI가 준 스크립트를 그대로 믿지 말고
  - 샘플로 먼저 실행해 결과를 눈으로 확인하고
  - 없는 파일/빈 파일 같은 '나쁜 입력'으로도 돌려 본다.

사용법:
  python ch07_log_top3.py [로그파일] [상위N]
  python ch07_log_top3.py                 # 기본: ch12/app.log, 상위 10
  python ch07_log_top3.py 없는파일.log     # 예외 처리 확인용
"""
import csv
import sys
from collections import Counter
from pathlib import Path

DEFAULT_LOG = Path(__file__).resolve().parent.parent / "ch12" / "app.log"
TARGET_LEVEL = "ERROR"   # 7-4a 가 'ERROR 줄'을 대상으로 했으므로 ERROR 만 센다


def count_messages(log_path):
    counter = Counter()
    with open(log_path, encoding="utf-8") as f:
        for line in f:
            parts = line.split(maxsplit=3)
            if len(parts) == 4 and parts[2] == TARGET_LEVEL:
                counter[parts[3].strip()] += 1
    return counter


def main():
    args = sys.argv[1:]
    log_path = args[0] if len(args) >= 1 else str(DEFAULT_LOG)
    top_n = int(args[1]) if len(args) >= 2 else 10

    try:
        counter = count_messages(log_path)
    except FileNotFoundError:
        print(f"[안내] 로그 파일을 찾을 수 없습니다: {log_path}")
        print("       경로를 확인하거나, 인자 없이 실행하면 기본 샘플(ch12/app.log)을 씁니다.")
        return 1

    top = counter.most_common(top_n)
    if not top:
        print(f"[안내] '{TARGET_LEVEL}' 줄이 없습니다. (빈 파일이거나 해당 레벨이 없음)")

    out = "error_top.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["message", "count"])
        w.writerows(top)

    print(f"상위 {len(top)}개 메시지 → {out}")
    for msg, n in top:
        print(f"  {n:>3}  {msg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
