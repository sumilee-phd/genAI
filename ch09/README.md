# 9장 — VS Code와 익스텐션 활용

## 실습 목록

### 실습 1. 작업 환경 만들기
이 저장소 폴더를 VS Code로 열고 Python, GitLens, Markdown All in One, Gemini Code Assist를 설치합니다.
설치 수와 제작자를 확인하는 습관을 들이세요.

### 실습 2. 터미널에서 실행과 디버깅
`Ctrl+\``로 통합 터미널을 열어 `python ../scripts/parse_log.py ../ch12/app.log`를 실행하고,
parse_log.py에 중단점(F9)을 찍어 F5 → 변수 패널에서 rows가 채워지는 과정을 관찰하세요.

### 실습 3. AI 제안 검증
AI 코딩 보조가 제안한 함수 하나를 받아 ① 무엇을 하는지 설명을 적고 ② 테스트로 동작을 확인합니다.

### 실습 4. 중단점으로 버그 찾기 (교재 9.2절 워크플로)
`buggy_counter.py`는 집계가 **두 배**로 나옵니다.
1. count_levels 줄에 중단점(F9) → F5 실행
2. 변수 패널에서 lines 길이를 ch12/app.log의 실제 줄 수와 비교
3. F10으로 진행하며 값이 어긋나는 첫 지점을 찾기
4. 원인 줄을 찾으면, 그 관찰을 한 문장으로 적어 AI에게 수정을 요청

## 결과 기록표
| 항목 | 기록 |
|---|---|
| buggy_counter의 원인 줄 |  |
| AI에게 준 관찰 문장 |  |
| 수정 후 ERROR/CRITICAL 개수 |  |
