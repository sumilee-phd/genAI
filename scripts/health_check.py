# -*- coding: utf-8 -*-
"""urls.txt의 주소들을 순서대로 호출해 상태 코드와 응답 시간을 출력한다.
외부 라이브러리 없이 표준 라이브러리만 사용한다. 사용법: python health_check.py"""
import time
import urllib.request
import urllib.error

def check(url, timeout=5):
    start = time.time()
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return resp.status, round((time.time() - start) * 1000)
    except urllib.error.HTTPError as e:
        return e.code, round((time.time() - start) * 1000)
    except Exception as e:
        return type(e).__name__, round((time.time() - start) * 1000)

if __name__ == '__main__':
    try:
        with open('urls.txt', encoding='utf-8') as f:
            urls = [u.strip() for u in f if u.strip() and not u.startswith('#')]
    except FileNotFoundError:
        urls = ['https://example.com']
        print('urls.txt가 없어 기본 주소로 실행합니다.')
    print(f"{'URL':40} {'상태':>8} {'응답(ms)':>9}")
    for url in urls:
        status, ms = check(url)
        print(f"{url:40} {str(status):>8} {ms:>9}")
