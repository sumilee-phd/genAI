# -*- coding: utf-8 -*-
"""[9장 실습 4] 이 스크립트는 레벨별 집계가 두 배로 나오는 버그가 있다.
중단점을 찍어 원인 줄을 찾아보라. (힌트: 변수 패널에서 lines의 길이를 관찰)

주의: 집계가 두 배로 나오는 것은 '의도된 버그'다. 이 버그를 직접 찾아 고치는 것이
이 실습의 목표다. (정답이 궁금하면 solutions/ch09_buggy_counter_fixed.py)"""
from pathlib import Path

# 견고화: 어느 폴더에서 실행해도 ch12/app.log 를 찾도록 경로를 파일 기준으로 잡는다.
# (이 줄은 실습용 '버그'와 무관하다. 경로 때문에 실행이 막히지 않게 한 것뿐이다.)
LOG = Path(__file__).resolve().parent.parent / "ch12" / "app.log"


def load_lines(path):
    cleaned = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.strip():
                cleaned.append(line)
            cleaned.append(line)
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
