# 기초 연습 02 - 바로 return, .items(), 안전하게 꺼내기, 도우미 함수, join

기초 연습 01에 이어서, 시험 07 B2·B3에 들어 있던 블록을 연습한다.
새로 나오는 문법은 대화의 **기초 3** 설명을 먼저 읽는다.

채점:

```bash
source ~/homeserver/lms-api/.venv/bin/activate
```

```bash
cd ~/homeserver/study/basics-02-return-items-helpers
```

```bash
pytest -v -k q1
```

(한 문제씩: `-k q1`, `-k q2` … 마지막에 `pytest -v` → 목표 `18 passed`)

| 파일 | 연습하는 블록 | 시험 07에서 쓰이는 곳 |
|---|---|---|
| `q1_first.py` | for 안에서 **찾으면 바로 return**, 함수 재사용 | B3 `is_allowed` |
| `q2_best.py` | `.items()`로 (이름, 값) 받기, **지금까지 최고** 기억하기 | B1 `current` 기억하기 |
| `q3_nested.py` | `.get(칸, {})` 다음 `.get(키)` | B1 `exec_args`, B2 `Install` 칸 |
| `q4_rules.py` | 도우미 함수 `matches` + **하나라도 맞으면 True** | **B3 전체** (주소 대신 색, 크기) |
| `q5_report.py` | `enumerate(..., start=1)`, `"\n".join(...)` | (새 도구) |

## 규칙

- **한줄코딩 금지**
- 변수 이름에 `list`, `dict`, `str`, `id`, `type`, `sum`, `max` 쓰지 않기 (파이썬이 원래 쓰는 이름)
- None과 비교할 때는 `is None` / `is not None`
- `for i in ...` 대신 뜻이 있는 이름 (`for word in words`, `for rule in rules`)
