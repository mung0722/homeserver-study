# 시험 6회차 - API 메뉴, 상태 코드, 자물쇠, 백그라운드
범위: Task 6 (`lms-api/app/main.py`의 `create_app`, `/health`, `/runs`, `/sync`, `build_app`)

채점:

```bash
source ~/homeserver/lms-api/.venv/bin/activate
```

```bash
cd ~/homeserver/study/exam-06-api-routes
```

```bash
pytest -v
```

---

## 이번 시험의 주제: 🍕 피자 가게 주문 API

Task 6의 LMS API를 **피자 가게**로 바꿨다. 오븐이 하나뿐이라 한 번에 한 판만 구울 수 있다.

| LMS API (Task 6) | 피자 API (시험) |
|---|---|
| `create_app(config, store, job)` | `create_app(store, staff_key, bake)` |
| `RunStore` | `OrderStore` (helpers.py, 완성본) |
| `execute_and_record` | `bake_and_record` (helpers.py, 완성본) |
| `run_sync` (진짜 LMS) | `real_bake` (진짜 오븐, 테스트에서 부르면 에러) |
| `X-API-Key` 헤더 | `X-Staff-Key` 헤더 (직원 키) |
| `app.state.sync_lock` | `app.state.oven_lock` |
| `POST /sync` → `{"run_id", "status": "running"}` | `POST /orders` → `{"order_id", "status": "baking"}` |
| `GET /runs`, `GET /runs/{run_id}` | `GET /orders`, `GET /orders/{order_id}` |
| `LmsError` / `LoginError` | `PizzaError` / `OvenError` |

`helpers.py`는 **이미 완성된 파일**이다. 읽기만 하고 고치지 않는다. 특히 `OrderStore`의 메서드 이름(`start`, `get`, `list`, `finish`, `fail`, `last_finished`)을 먼저 읽어 둘 것.

---

## Part A. 개념 문제 → `answers.md`에 작성

**A1. 클로저**

```python
def make_greeter(greeting):
    def greet(name):
        return greeting + ", " + name
    return greet


hi = make_greeter("안녕")
yo = make_greeter("야")
```

각 식의 결과를 쓰시오.

- (1) `hi("민수")`
- (2) `yo("지수")`
- (3) `make_greeter("헬로")("톰")`
- (4) `hi is yo`

```python
topping = "치즈"


def show():
    return topping


topping = "페퍼로니"
```

- (5) 이 상태에서 `show()`의 결과는? (함수를 **만들 때**의 값인가, **부를 때**의 값인가?)

**A2. 상태 코드**

아래는 B1, B2를 완성한 피자 API다. 지금 **오븐은 굽는 중(잠김)**이고, 저장소에는 1번 주문만 있다.

각 요청의 상태 코드를 쓰시오. (200 / 202 / 401 / 404 / 409 / 422)

- (1) `GET /orders/abc`
- (2) `GET /orders/77`
- (3) `GET /orders?limit=51`
- (4) `POST /orders` (헤더 없음)
- (5) `POST /orders` (올바른 키)
- (6) `POST /orders` (틀린 키)
- (7) `GET /orders/1`
- (8) 오븐이 다 구워서 자물쇠가 풀린 뒤 `POST /orders` (올바른 키)

**A3. 자물쇠**

```python
import threading

lock = threading.Lock()

print(lock.acquire(blocking=False))    # ㉠
print(lock.acquire(blocking=False))    # ㉡
lock.release()
print(lock.locked())                   # ㉢
```

- (1) ㉠, ㉡, ㉢의 출력은?
- (2) ㉡ 줄을 `print(lock.acquire())`로 바꾸면 프로그램은 어떻게 되는가?
- (3) 위 코드 맨 끝에 `lock.release()`를 한 번 더 쓰면? (에러 이름)
- (4) 피자 API에서 `blocking=False`를 빼먹으면, 오븐이 굽는 중에 들어온 두 번째 주문은 어떻게 되는가?

**A4. 괄호 = 지금 실행**

```python
jobs = []


def add_task(fn):
    jobs.append(fn)


def bake():
    print("굽는 중")
    return "피자"


add_task(bake)          # ㉠
add_task(bake())        # ㉡
```

- (1) ㉠ 줄을 실행할 때 출력되는 것은? (없으면 "없음")
- (2) ㉡ 줄을 실행할 때 출력되는 것은? 그리고 `jobs[1]`에 들어 있는 것은?
- (3) `print(jobs[0]())`의 출력은?
- (4) `jobs[1]()`을 실행하면? (에러 이름)

**A5. 정리하고 다시 던지기**

```python
def start(fn):
    try:
        order_id = fn()
    except Exception:
        print("정리")
        raise          # ← (가) 이 줄이 있을 때 / (나) 이 줄을 지웠을 때
    return order_id


def broken():
    raise KeyError("디스크")
```

`start(broken)`을 실행했을 때

- (1) (가)의 출력과, 밖으로 나오는 에러 이름은?
- (2) (나)의 출력과, 밖으로 나오는 에러 이름은?
- (3) (가)가 더 좋은 이유를 한 문장으로.

**A6. 기본값은 언제 계산될까**

```python
import time


def stamp(t=time.time()):
    return t


a = stamp()
time.sleep(1)
b = stamp()
```

- (1) `a == b`의 결과는? 이유는?
- (2) `def make(now=time.time()): return now()`를 만들고 `make()`를 부르면? (에러 이름)
- (3) (2)를 고치려면 기본값을 어떻게 써야 하는가?

**A7. 헤더와 키 비교**

- (1) `x_staff_key: str | None = Header(default=None)`은 어떤 이름의 헤더를 읽는가?
- (2) 키를 헤더 대신 주소(`/orders?key=...`)로 받으면 왜 위험한가?
- (3) `==` 대신 `secrets.compare_digest`를 쓰는 이유는?
- (4) `secrets.compare_digest("피자", "피자")`를 실행하면? (결과 또는 에러 이름) 그래서 우리는 무엇을 붙였나?

**A8. 진짜 서버로 띄우기**

`uvicorn app.main:build_app --factory --host 0.0.0.0 --port 8001`

- (1) `--factory`는 무슨 뜻인가?
- (2) `--host`를 빼면(기본값 `127.0.0.1`) Mac 브라우저에서 접속하면 어떻게 되는가? 왜?
- (3) `build_app()` 함수를 따로 두지 않고 `main.py` 맨 아래에 `app = create_app(load_config(), RunStore(...))`라고 쓰면 테스트에서 어떤 문제가 생기는가?

---

## Part B. 코딩 문제 → `q*.py`의 `# TODO` 채우기

> 모든 코드는 **한줄코딩 금지**: 긴 호출은 인자 한 줄에 하나.
> 막히면 `~/homeserver/lms-api/app/main.py`를 옆에 띄워 놓고 **번역**한다.

### B1. `q1_app.py` - 읽기 메뉴 (TODO 1, 3~6)

1. **`last_order_info()`**: `store.last_finished()`를 꺼낸다.
    - 없으면 `None`
    - `status`가 `"failed"`면 `summary = "[에러종류] 메시지"`. 메시지가 `None`이면 `"[에러종류]"`만
    - 그 밖에는 주문의 `summary`
    - 돌려줄 것: `{"id": ..., "status": ..., "summary": ...}` (키 세 개만)
2. **`GET /health`**
    - 마지막으로 끝난 주문이 **없거나** `"failed"`면 `"degraded"`, 아니면 `"ok"`
    - 돌려줄 것: `{"service": "pizza", "status": ..., "last_order": last_order_info()}`
3. **`GET /orders?limit=`**: 기본 10, 1 이상 50 이하. 범위 밖이면 422 (직접 `if`로 검사하지 말 것)
4. **`GET /orders/{order_id}`**: 있으면 그 주문, 없으면 **404** (`detail`에 설명 글자)

### B2. `q1_app.py` - 주문 받기 `POST /orders` (TODO 1, 2, 7~13)

1. `app.state.oven_lock`에 `threading.Lock()`
2. 성공 응답 코드는 **202**
3. 헤더 `X-Staff-Key`로 직원 키를 받는다.
4. 순서대로:
    1. 키가 없으면 **401**
    2. `secrets.compare_digest`로 비교해서 틀리면 **401**
    3. **요청마다** `app.state.oven_lock`을 꺼내서, **기다리지 않고** 잠그기를 시도. 실패하면 **409**
    4. `order_id = store.start()`. 여기서 에러가 나면 자물쇠를 풀고 **원래 에러를 그대로 다시 던진다.**
    5. 안쪽 함수 `bake_in_background()`를 만들어 `bake_and_record(store, order_id, bake)`를 부르고, **성공이든 실패든** 자물쇠를 푼다.
    6. 그 함수를 `background_tasks`에 **예약**한다.
    7. `{"order_id": order_id, "status": "baking"}`을 돌려준다.

> 키가 없으면 자물쇠는 **건드리지도 않는다.** (채점기가 확인함)

### B3. `q3_requests.py` - 요청 시나리오 직접 쓰기

`MY_REQUESTS`: `(method, path, key, 정답코드)` 튜플의 리스트. 채점기가 **빈 저장소의 새 가게**에서 위에서부터 차례로 요청을 보내고, 결과 코드가 정답과 같은지 본다. 요청은 **여러분의 `q1_app.py`**로 보내므로 B1, B2를 먼저 완성할 것.

- `key`: `None`(헤더 없음) / `"good"`(올바른 키) / `"wrong"`(틀린 키)
- 채점기가 검사하는 것:
    - 8줄 이상
    - 정답 코드에 200, 202, 401, 404, 422가 모두 있는가
    - `POST`의 401이 **키 없음**과 **틀린 키** 두 경우 모두 있는가
    - 422가 **`/orders/숫자아닌것`**과 **`limit` 범위 밖** 두 경우 모두 있는가
    - **같은 주소**가 처음엔 404였다가, 주문을 넣은 **뒤에는** 200이 되는 흐름이 있는가
    - 모든 줄의 정답이 실제 결과와 같은가

> 409는 넣지 않아도 된다. (TestClient는 백그라운드를 끝낸 뒤 돌아오기 때문에 요청만으로는 '굽는 중'을 만들 수 없다)

> 새 도구 / 다시 보기
> - `lock.locked()` → 지금 잠겨 있으면 True
> - `raise` (혼자) → 지금 처리 중인 에러를 그대로 다시 던진다
> - `client.request("GET", "/orders?limit=5")` → 메서드를 글자로 받아 요청 (B3 채점기가 사용)
> - `OrderStore`는 진짜 DB 대신 리스트를 쓴다. 메서드 이름만 같으면 create_app은 신경 쓰지 않는다. (덕 타이핑)
