# 기초 연습 01 - list, dict, 반복하며 기억하기

시험 07 Part B로 돌아가기 전에, 그 안에 들어 있던 **기초 블록**을 하나씩 따로 연습한다.
문제 하나 = 블록 하나. 한 번에 다 조합하는 문제는 없다.

채점:

```bash
source ~/homeserver/lms-api/.venv/bin/activate
```

```bash
cd ~/homeserver/study/basics-01-list-dict-loop
```

```bash
pytest -v
```

> 이번 채점기는 문제 파일을 **하나씩 따로** 불러온다.
> 한 파일에 문법 에러가 있어도 다른 파일은 따로 채점된다.

| 파일 | 연습하는 블록 | 시험 07에서 쓰이는 곳 |
|---|---|---|
| `q1_filter.py` | 빈 list + for + 조건 + `append` | B2 문제 목록 모으기 |
| `q2_count.py` | dict에 넣기, `in`으로 이름표 확인 | B1 결과 dict 만들기 |
| `q3_setting.py` | `strip`, `startswith`, `split("=", 1)`, 보호 장치 | B1 한 줄 처리 |
| `q4_group.py` | **지금 칸 기억하기** (`current`), `continue`, `[1:-1]` | B1 전체 뼈대 |
| `q5_check.py` | `.get`, `in`, `if/elif`, 순서대로 메시지 | B2 전체 뼈대 |

## 푸는 순서 (추천)

1. 한 문제씩 푼다. **q1부터.**
2. 한 문제를 다 쓰면 그 문제만 채점해 본다:

```bash
pytest -v -k q1
```

3. 막히면 기초 1, 기초 2 설명(대화)의 예제를 다시 본다. 특히 q4는 기초 2의 `group` 함수와 거의 같다.
4. 모르는 부분은 `pass`로 남겨 둔다. (문법 에러를 만들지 않기)

## 규칙

- **한줄코딩 금지**
- `x = x.append(...)` 금지 (기초 1 ③)
- 꺼낼 때 없을 수도 있으면 `d[k]` 대신 `d.get(k)` (기초 1 ⑤)
