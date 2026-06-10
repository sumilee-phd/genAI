# -*- coding: utf-8 -*-
"""[9장 실습 4] 이 스크립트는 레벨별 집계가 두 배로 나오는 버그가 있다.
중단점을 찍어 원인 줄을 찾아보라. (힌트: 변수 패널에서 lines의 길이를 관찰)"""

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
    lines = load_lines('../ch12/app.log')
    for level, n in count_levels(lines).items():
        print(level, n)
