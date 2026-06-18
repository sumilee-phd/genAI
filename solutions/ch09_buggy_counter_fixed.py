# -*- coding: utf-8 -*-
"""[9장 실습 4 정답] buggy_counter.py 의 '두 배 버그'를 고친 버전.

무엇이 문제였나?
  원본 load_lines 는 이렇게 되어 있었다.

      for line in f:
          if line.strip():
              cleaned.append(line)   # 빈 줄이 아니면 추가
          cleaned.append(line)       # ← 들여쓰기 밖! 모든 줄을 '한 번 더' 추가

  두 번째 append 가 if 블록 밖에 있어서, 빈 줄이 아닌 모든 줄이 리스트에 두 번 들어갔다.
  그래서 집계가 정확히 두 배(ERROR 12, CRITICAL 2)로 나왔다.

관찰 한 문장(디버거로 확인한 사실):
  "load_lines 가 돌려준 리스트 길이가 원본 줄 수의 두 배였다."
  → 원인은 집계 함수가 아니라 '읽어 들이는 단계'에 있었다.

고친 방법: 잘못 추가된 한 줄을 지운다. (아래)
"""
from pathlib import Path

LOG = Path(__file__).resolve().parent.parent / "ch12" / "app.log"


def load_lines(path):
    cleaned = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.strip():
                cleaned.append(line)
            # (버그였던 cleaned.append(line) 한 줄을 제거했다)
    return cleaned


def count_levels(lines):
    counts = {}
    for line in lines:
        parts = line.split(maxsplit=3)
        if len(parts) == 4 and parts[2] in ('ERROR', 'CRITICAL'):
            counts[parts[2]] = counts.get(parts[2], 0) + 1
    return counts


if __name__ == '__main__':
    lines = load_lines(LOG)
    for level, n in count_levels(lines).items():
        print(level, n)
    # 기대 출력: ERROR 6 / CRITICAL 1
