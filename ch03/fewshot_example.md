# Few-shot 예시 (교재 3장 실습 1)

시스템 프롬프트나 요청문에 아래처럼 입력→출력 쌍을 2개 이상 보여 주면 형식이 고정됩니다.

```
다음 형식으로 로그를 CSV로 변환해 주세요.

입력: 2026-06-10 14:03:41 ERROR payment-api DB connection timeout (pool exhausted)
출력: 2026-06-10,14:03:41,ERROR,payment-api,DB connection timeout (pool exhausted)

입력: 2026-06-10 14:05:02 WARN  gateway payment-api 헬스체크 연속 실패 3회
출력: 2026-06-10,14:05:02,WARN,gateway,payment-api 헬스체크 연속 실패 3회

이제 아래 로그를 같은 형식으로 변환해 주세요.
[로그 붙여넣기]
```

**경계 사례를 예시에 포함하세요.** 메시지에 쉼표가 들어 있는 줄, 레벨이 없는 줄을 예시로 주면
실제 데이터에서 형식이 깨지는 일이 크게 줄어듭니다.
