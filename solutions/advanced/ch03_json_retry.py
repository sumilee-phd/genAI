# -*- coding: utf-8 -*-
"""[3장 심화 정답] 구조화 출력 + 검증 재시도 루프.

모델 응답을 JSON으로 받되, 형식이 깨질 수 있으므로 파싱에 실패하면
"JSON만 다시 달라"고 자동으로 재요청한다. 몇 번 만에 성공했는지도 기록한다.

핵심은 '검증 루프'의 구조다. 네트워크 없이 검증할 수 있도록, 기본 실행은
처음 몇 번은 일부러 깨진 응답을 주는 가짜 모델(fake_model)로 시연한다.
실제 API로 바꾸는 법은 아래 real_model_call 주석을 보라.

사용법:
  python ch03_json_retry.py
"""
import json


def ask_json(model_fn, prompt, max_retries=4):
    """model_fn(prompt)->str 을 호출하고, JSON 파싱에 성공할 때까지 재요청한다.
    반환: (파싱된 dict 또는 None, 시도 횟수)"""
    attempt = 0
    last_text = ""
    while attempt < max_retries:
        attempt += 1
        text = model_fn(prompt if attempt == 1 else
                        prompt + "\n\n이전 응답이 올바른 JSON이 아니었습니다. "
                                 "설명 없이 JSON 객체만 출력하세요.")
        last_text = text
        try:
            return json.loads(_strip_fences(text)), attempt
        except json.JSONDecodeError:
            continue
    print(f"[실패] {max_retries}회 시도에도 JSON 파싱 실패. 마지막 응답:\n{last_text}")
    return None, attempt


def _strip_fences(text):
    """```json ... ``` 같은 코드펜스를 떼어 낸다(흔한 형식 오염)."""
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[-1]
        if t.endswith("```"):
            t = t.rsplit("```", 1)[0]
    return t.strip()


# ── 시연용 가짜 모델: 1·2번째는 깨진 응답, 3번째에 올바른 JSON ──────────────
_calls = {"n": 0}
def fake_model(prompt):
    _calls["n"] += 1
    if _calls["n"] == 1:
        return "다음과 같이 정리했습니다: 원인은 세 가지입니다 ..."   # JSON 아님
    if _calls["n"] == 2:
        return '```json\n{"causes": ["풀 고갈", "타임아웃",]}\n```'       # 깨진 JSON(쉼표)
    return '```json\n{"causes": ["DB 커넥션 풀 고갈", "쿼리 지연", "재시도 폭증"]}\n```'


# ── 실제 API로 바꾸려면 이 함수를 model_fn 으로 넘기면 된다 ─────────────────
def real_model_call(prompt):  # pragma: no cover (네트워크/키 필요)
    from google import genai
    client = genai.Client()  # GEMINI_API_KEY 환경 변수 사용
    r = client.models.generate_content(model="gemini-3-flash", contents=prompt)
    return r.text


if __name__ == "__main__":
    prompt = ("결제 API 500 에러의 원인 후보를 JSON으로. "
              '형식: {"causes": ["...", "..."]}')
    result, tries = ask_json(fake_model, prompt)
    print(f"성공까지 시도 횟수: {tries}")
    print("파싱 결과:", result)

    # 자기검증: 가짜 모델은 3번째에 성공하고, causes가 3개여야 한다.
    assert tries == 3, f"기대 3회, 실제 {tries}회"
    assert result and len(result["causes"]) == 3
    print("\nself-check 통과: 검증 루프가 깨진 응답을 걸러 내고 3번째에 성공")
