# -*- coding: utf-8 -*-
"""[3장 실습 6] Gemini API 첫 호출. 교재 3.8절의 다섯 줄 예제다.
사전 준비: pip install google-genai / 환경 변수 GEMINI_API_KEY 등록
모델 이름은 AI Studio의 모델 목록에서 현재 사용 가능한 것으로 바꿔도 된다."""
from google import genai

client = genai.Client()  # GEMINI_API_KEY 환경 변수를 자동으로 읽는다
response = client.models.generate_content(
    model="gemini-3-flash",
    contents="결제 API에서 500 에러가 늘어나는 일반적인 원인 3가지를 한 줄씩 정리해 줘.")
print(response.text)
