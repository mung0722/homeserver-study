# 시험 5회차 - 함수 넘기기, 실행 기록, 상태 판정
범위: Task 5 (`app/job.py`의 `run_sync`, `execute_and_record` / `app/health.py`의 `compute_status`)

채점:

```bash
source ~/homeserver/lms-api/.venv/bin/activate
```

```bash
cd ~/homeserver/study/exam-05-jobs-status
```

```bash
pytest -v
```

---

## 이번 시험의 주제: 🌱 자동 물주기 로봇

Task 5의 LMS 동기화를 **화분 물주기**로 바꿨다.

| LMS 동기화 (Task 5) | 물주기 로봇 (시험) |
|---|---|
| `scrape_fn(config)` -> (과제 리스트, 읽기 실패 수) | `plants_fn()` -> (물 줄 식물 리스트, 센서 고장 수) |
| `service_factory(path)` -> 캘린더 서비스 | `pump_factory()` -> 펌프 |
| `sync_calendar(...)` | `pump.water(이름)` |
| `ScrapeError` | `SensorError` |
| `SyncResult` | `WaterResult` |
| `RunStore` | (가짜) 기록 저장소 |
| `compute_status` (13시간) | `compute_status` (24시간) |

`helpers.py`는 **이미 완성된 파일**이다. 읽기만 하고 고치지 않는다.

---

## Part A. 개념 문제 -> `answers.md`에 작성

**A1. 괄호와 실행 순서**

```python
def get_name():
    print("이름 꺼냄")
    return "민수"

def greet(name_fn):
    print("인사 시작")
    return "안녕 " + name_fn()
```

각 줄을 **따로** 실행했을 때 출력되는 것과 결과(또는 에러 이름)를 쓰시오.

- (1) `greet(get_name)`
- (2) `greet(get_name())`  (힌트: 인자가 먼저 계산된다. 그다음 `"민수"()`는?)
- (3) `x = get_name` 다음 `print(x is get_name)`

**A2. except 순서와 return**

```python
class PlantError(Exception):
    pass

class SensorError(PlantError):
    pass

def run(job):
    try:
        job()
    except PlantError:
        print("A")
        return "예상한 실패"
    except Exception:
        print("B")
        return "모르는 실패"
    print("C")
    return "성공"
```

아래 각 경우에 **출력되는 글자**와 **돌려주는 값**을 쓰시오.

- (1) `job`이 `SensorError`를 던진다.
- (2) `job`이 `KeyError`를 던진다.
- (3) `job`이 에러 없이 끝난다.
- (4) 첫 번째 `except PlantError:` 블록의 `return "예상한 실패"`를 지우면 (1)의 출력과 돌려주는 값은?

**A3. 짧은 회로 (`and` / `or`)**

```python
last = None
name = ""
```

각 식의 결과(값 또는 에러 이름)를 쓰시오.

- (1) `last is not None and last["status"] == "failed"`
- (2) `last["status"] == "failed" and last is not None`
- (3) `last is None or last["status"] == "failed"`
- (4) `name or "익명"`

> 새 문법 `or`: `A or B`에서 **A가 참이면 B를 보지도 않고 A**를, A가 거짓이면 B를 돌려준다. (`and`의 반대)

**A4. frozen dataclass**

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Box:
    a: int
    b: str

x = Box(1, "가")
y = Box(a=1, b="가")
```

- (1) `x == y`의 결과는? 왜 그런가?
- (2) `x is y`의 결과는?
- (3) `x.a = 5`를 실행하면 어떻게 되는가?
- (4) `SyncResult`를 frozen으로 만든 이유는?

**A5. 경계값**

규칙: "마지막으로 물 준 지 **24시간 이상** 지났으면 `degraded`"

- (1) 이 규칙을 비교식으로 쓰면 `now - last_watered_at ??? DRY_AFTER`. `???` 자리에 들어갈 기호는?
- (2) 23시간, 24시간, 25시간 전에 물 줬을 때 각각 `ok`/`degraded` 중 무엇인가?
- (3) 누군가 (1)의 기호를 실수로 반대쪽(`>=` ↔ `>`)으로 바꿨다. (2)의 세 경우 중 **이 실수를 잡아내는 경우**는 몇 시간짜리인가?

**A6. monkeypatch와 import**

`helpers.py`에 `send_report` 함수가 있다. `q1_watering.py`에서 이 함수를 가져오는 방법이 두 가지 있다.

```python
# 방법 가
from helpers import send_report
...
send_report(summary)
```

```python
# 방법 나
import helpers
...
helpers.send_report(summary)
```

테스트는 `monkeypatch.setattr("q1_watering.send_report", fake_report)`로 바꿔 끼운다.

- (1) 방법 가와 나 중 이 테스트와 맞는 것은? 이유는?
- (2) 맞지 않는 방법을 쓰면 `monkeypatch.setattr` 줄에서 어떤 에러가 나는가?

**A7. 만들어지지 않은 변수**

```python
def f(job):
    try:
        result = job()
    except Exception:
        print("실패")
    return result
```

- (1) `job`이 에러를 던지면 어떻게 되는가? (출력과 에러 이름)
- (2) 고치는 방법 한 가지를 쓰시오.

**A8. Git**
- (1) `rm -r legacy`와 `git rm -r legacy`의 차이는?
- (2) `git status --short`에서 `D `(왼쪽 칸)는 무슨 뜻인가?

---

## Part B. 코딩 문제 -> `q*.py`의 `# TODO` 채우기

> 모든 코드는 **한줄코딩 금지**: 긴 호출은 인자 한 줄에 하나.
> 막히면 `~/homeserver/lms-api/app/job.py`와 `health.py`를 옆에 띄워 놓고 **번역**한다.

### B1. `q1_watering.py` - 물주기 1회 실행 (`run_sync` 응용)

1. `helpers`에서 `SensorError`와 `send_report`를 **이름으로** 가져온다.
2. `WaterResult`: 값이 안 바뀌는 dataclass. 필드는 이 순서로 `checked`, `watered`, `unreadable`(모두 int), `summary`(str)
3. `run_watering(plants_fn, pump_factory) -> WaterResult`
    1. `plants_fn()`을 불러 `(식물 이름 리스트, 센서 고장 수)`를 받는다.
    2. 식물이 0개이고 고장도 0개면: `summary = "물 줄 식물 없음"`. **펌프를 만들지 않는다.**
    3. 그 밖의 경우:
        - 식물이 1개 이상이면 `pump_factory()`로 펌프를 **딱 한 번** 만들고, 식물마다 `pump.water(이름)`을 부른다. 돌려준 값이 `True`인 것만 `watered`로 센다.
        - `summary = f"식물 {checked}개 중 {watered}개 물 줌"`
    4. 어느 경우든 summary가 정해지면 `send_report(summary)`로 알린다.
    5. 고장이 1개 이상이면, **물 주기와 알림을 마친 뒤에** `SensorError(f"센서 {고장 수}개를 읽지 못함")`을 던진다.
    6. 아니면 `WaterResult`를 돌려준다. (`checked` = 식물 수)

### B2. `q2_record.py` - 실행하고 기록하기 (`execute_and_record` 응용)

`execute_and_record(store, job) -> None`

- `job()`을 실행한다.
- 성공하면 `store.finish(result)`
- `PlantError`(와 그 자식들)이면 `store.fail(에러이름, 메시지글자)`
- 그 밖의 에러면 `store.fail(에러이름, None)` (메시지에 비밀이 섞일 수 있음)
- 에러를 **밖으로 다시 던지지 않는다.**
- 실패를 기록한 뒤 `store.finish`가 불리면 안 된다.

### B3. `q3_status.py` - 상태 판정과 경계값 테스트 쓰기

1. `compute_status(last_run, last_watered_at, now) -> str`
    - `last_run`: `{"status": "success"}` 또는 `{"status": "failed"}` 또는 `None`
    - 규칙 (위에서부터 차례로):
        1. `last_run`이 있고 그 `status`가 `"failed"`면 `"degraded"`
        2. `last_watered_at`이 `None`이면 `"degraded"`
        3. 마지막으로 물 준 지 `DRY_AFTER`(24시간) **이상** 지났으면 `"degraded"`
        4. 그 밖에는 `"ok"`
2. `MY_CASES`: **여러분이 직접 쓰는 테스트 데이터**. `(last_run, 몇_시간_전, 정답)` 튜플의 리스트
    - `몇_시간_전`이 `None`이면 "물 준 기록 없음"이라는 뜻
    - 채점기가 검사하는 것:
        - 모든 줄의 정답이 규칙과 맞는가
        - **24시간 딱**, 24시간보다 **조금 적은** 값, **조금 많은** 값이 모두 있는가
        - `last_run`이 `"failed"`인 줄과 `None`인 줄이 있는가

> 새 도구 / 다시 보기
> - `dataclasses.FrozenInstanceError` -> frozen dataclass의 값을 바꾸려 할 때 나는 에러
> - `A or B` -> A가 참이면 A, 거짓이면 B
> - `timedelta(hours=23.5)` -> 소수 시간도 된다
> - B2는 진짜 DB 대신 채점기가 만든 **가짜 저장소**로 검사한다. `store`가 무엇이든 `.finish(...)`, `.fail(...)`만 있으면 된다. (덕 타이핑)
