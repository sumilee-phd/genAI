# -*- coding: utf-8 -*-
"""[12장 실습 2 정답] parse_log.py 에 예외 처리를 더한 버전.

원본(ch12/parse_log.py)은 일부러 예외 처리가 없다. 실습 2는 직접
'빈 파일'과 '존재하지 않는 경로'를 넣어 무슨 일이 일어나는지 보고,
아래처럼 예외 처리를 더해 보는 것이 목표다.

추가한 안전장치
  1) 파일이 없을 때(FileNotFoundError) → 스택 트레이스 대신 친절한 안내 후 종료
  2) 빈 파일·ERROR가 하나도 없을 때 → 그 사실을 분명히 알려 준다
  3) 입력을 안 줘도 ch12/app.log 를 기본값으로 (어느 폴더에서 실행하든 동작)

사용법:
  python ch12_parse_log_robust.py [로그파일]
  python ch12_parse_log_robust.py 없는파일.log   # 안내 메시지 확인용
"""
import csv
import sys
from pathlib import Path

DEFAULT_LOG = Path(__file__).resolve().parent.parent / "ch12" / "app.log"
LEVELS = ("ERROR", "CRITICAL")


def extract_errors(log_path):
    rows = []
    with open(log_path, encoding="utf-8") as f:
        for line in f:
            parts = line.split(maxsplit=3)
            if len(parts) == 4 and parts[2] in LEVELS:
                rows.append(parts[:3] + [parts[3].strip()])
    rows.sort(key=lambda r: (r[0], r[1]))
    return rows


def main():
    log_path = sys.argv[1] if len(sys.argv) > 1 else str(DEFAULT_LOG)
    try:
        rows = extract_errors(log_path)
    except FileNotFoundError:
        print(f"[안내] 로그 파일을 찾을 수 없습니다: {log_path}")
        print("       경로를 확인하거나, 인자 없이 실행하면 기본 샘플(ch12/app.log)을 씁니다.")
        return 1
    except PermissionError:
        print(f"[안내] 파일을 읽을 권한이 없습니다: {log_path}")
        return 1

    if not rows:
        print("[안내] ERROR/CRITICAL 줄이 없습니다. (빈 파일이거나 정상 로그입니다)")
        # 그래도 헤더만 있는 빈 결과 파일을 남겨, 다음 단계가 파일 없음으로 깨지지 않게 한다.

    with open("errors.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["date", "time", "level", "message"]] + rows)
    print(f"{len(rows)} 건 저장 → errors.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
