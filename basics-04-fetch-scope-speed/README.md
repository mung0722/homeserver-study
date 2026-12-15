# 기초 연습 04 - fetch 에러, 함수 밖 코드, 속도 계산, textContent

Task 12 퀴즈에서 틀린 곳(Q1, Q2, Q4, Q5)만 모아 연습한다.
JavaScript 문제도 있다. 채점기가 **진짜 브라우저(Playwright)** 를 띄워서 내 `.js` 파일을 실행해 본다.

채점:

```bash
source ~/homeserver/lms-api/.venv/bin/activate
```

```bash
cd ~/homeserver/study/basics-04-fetch-scope-speed
```

```bash
pytest -v -k q1
```

(한 문제씩: `-k q1`, `-k q2` … 마지막에 `pytest -v` → 목표 `13 passed`)

| 파일 | 연습하는 것 | Task 12 에서 쓰인 곳 |
|---|---|---|
| `q1_fetch.js` | `response.ok` 확인, `throw`, `try / catch` | `getJson`, `refreshSystem` (퀴즈 Q1) |
| `q2_scope.js` | **함수 밖 코드는 읽자마자 실행**, 매개변수는 함수 안에서만 | 전력 게이지 넣다가 터진 버그 (퀴즈 Q4) |
| `q3_speed.py` | 진짜 랜카드만 더하기, **늘어난 양 ÷ 시간**, 반복문 밖에서 기억하기 | `network.py`, `sample_forever` (퀴즈 Q5) |
| `q4_text.js` | `innerHTML` 대신 `textContent` | `makeLogLine` (퀴즈 Q2) |

## 규칙

- **한줄코딩 금지**
- 변수 이름에 `list`, `dict`, `str`, `id`, `type`, `sum`, `max` 쓰지 않기
- None 과 비교할 때는 `is None` / `is not None`
- JavaScript 에서 `null` 과 비교할 때는 `===`
- `for i in ...` 대신 뜻이 있는 이름
- `test_grading.py` 는 고치지 않기

## JavaScript 문제가 틀렸을 때

채점기는 브라우저에서 난 에러를 실패 메시지에 같이 보여 준다.
예: `ReferenceError: data is not defined` → 대시보드에서 F12 Console 로 보던 그 에러다.
