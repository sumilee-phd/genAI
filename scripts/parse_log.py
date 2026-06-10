# -*- coding: utf-8 -*-
"""app.log에서 ERROR 이상만 추출해 시간순으로 errors.csv에 저장한다.
교재 12.4절의 예제와 동일한 코드다. 사용법: python parse_log.py [로그파일]"""
import csv
import sys

log_path = sys.argv[1] if len(sys.argv) > 1 else 'app.log'
levels = ('ERROR', 'CRITICAL')
rows = []
with open(log_path, encoding='utf-8') as f:
    for line in f:
        parts = line.split(maxsplit=3)
        if len(parts) == 4 and parts[2] in levels:
            rows.append(parts[:3] + [parts[3].strip()])
rows.sort(key=lambda r: (r[0], r[1]))
with open('errors.csv', 'w', newline='', encoding='utf-8') as f:
    csv.writer(f).writerows([['date', 'time', 'level', 'message']] + rows)
print(len(rows), '건 저장')
