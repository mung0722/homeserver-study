# 기초 연습 03 - async/await, gather, 시간 제한, 거르기, [] vs .get, 얼린 dataclass

Task 10 퀴즈에서 비어 있던 곳만 모아 연습한다.
새로 나오는 문법은 대화의 **기초 03 설명**을 먼저 읽는다.

채점:

```bash
source ~/homeserver/lms-api/.venv/bin/activate
```

```bash
cd ~/homeserver/study/basics-03-async-guards
```

```bash
pytest -v -k q1
```

(한 문제씩: `-k q1`, `-k q2` … 마지막에 `pytest -v` → 목표 `23 passed`)

| 파일 | 연습하는 블록 | Task 10에서 쓰인 곳 |
|---|---|---|
| `q1_cafe.py` | `async def`, `await`, **for 안 await vs gather** | `check_all` (퀴즈 Q1) |
| `q2_timeout.py` | `asyncio.timeout`, `except TimeoutError` | `check_service` 1단계 |
| `q3_judge.py` | **위에서부터 거르기**(early return)로 ok / degraded / down | `check_service` 2~5단계 (퀴즈 Q3) |
| `q4_keys.py` | 꼭 있어야 하는 키는 `[]`, 없어도 되는 키는 `.get` | `load_services` (퀴즈 Q8) |
| `q5_frozen.py` | `@dataclass(frozen=True)` | `Service` (퀴즈 Q7) |
| `q6_helper.py` | `asyncio.create_task`로 **뒤에서 따로** 돌리기, `.cancel()` | `lifespan` (퀴즈 Q4) |

## 규칙

- **한줄코딩 금지**
- 변수 이름에 `list`, `dict`, `str`, `id`, `type`, `sum`, `max` 쓰지 않기
- None과 비교할 때는 `is None` / `is not None`
- `for i in ...` 대신 뜻이 있는 이름
- 이번 문제들은 **시간을 재서** 채점한다. 문제에 없는 `asyncio.sleep`을 넣지 않기
