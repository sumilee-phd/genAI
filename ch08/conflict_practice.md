# 충돌 재현·해결 따라하기 (교재 8장 실습 5)

연습용 새 폴더에서 그대로 입력하면 됩니다. 5분이면 충돌을 한 번 겪고 해결까지 끝납니다.

```
mkdir conflict-lab
cd conflict-lab
git init
echo 결제 API 점검 도구 > README.md
git add .
git commit -m "최초 커밋"

git branch feature-a
git branch feature-b

git switch feature-a
echo 결제 API 점검 도구 (타임아웃 추가) > README.md
git commit -am "feature-a: 타임아웃 설명 추가"

git switch feature-b
echo 주문 API 점검 도구 > README.md
git commit -am "feature-b: 대상 API 변경"

git switch main
git merge feature-a        # 먼저 합친 쪽은 문제없이 병합된다
git merge feature-b        # 같은 줄을 고쳤으므로 여기서 충돌!
```

충돌이 나면 README.md를 열어 표시를 확인하고,
1. 남길 내용을 정하고(둘을 합친 새 문장도 좋습니다)
2. `<<<<<<<` `=======` `>>>>>>>` 세 줄을 지우고
3. 저장 후 마무리합니다.

```
git add README.md
git commit -m "feature-a/b 충돌 해결: 두 변경 의도를 합침"
git log --oneline    # 병합 결과 확인
```

VS Code로 폴더를 열면 충돌 구간 위에 [현재 변경 수락] [수신 변경 수락] 버튼이 보입니다. (교재 9장)
