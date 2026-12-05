"""
시험 6회차 자동 채점기 - 수정 금지!

새로 나오는 문법:
    inspect.getsource(함수)
        -> 함수의 소스 코드를 글자로 가져온다 (compare_digest를 썼는지 확인용)
    TestClient(app, raise_server_exceptions=False)
        -> 서버 안에서 에러가 나도 테스트로 던지지 않고 500 응답으로 돌려받는다
    lock.locked()
        -> 자물쇠가 지금 잠겨 있으면 True
"""
import inspect
import threading

import pytest
from fastapi.testclient import TestClient

import q1_app
from helpers import OrderStore, OvenError
from q1_app import create_app
from q3_requests import MY_REQUESTS

KEY = "pepperoni-key-1234"
GOOD = {"X-Staff-Key": KEY}


# -- 채점용 가짜들 --

def ok_bake():
    return "페퍼로니 완성"


def oven_broken_bake():
    raise OvenError("오븐 과열")


class FakeLock:
    """
    진짜 자물쇠 대신 쓰는 가짜.
    free=False면 '이미 잠겨 있음'을 흉내 낸다.
    blocking=True로 부르면 (= 기다리려 하면) 바로 실패시킨다.
    """

    def __init__(self, free):
        self.free = free
        self.acquire_calls = 0

    def acquire(self, blocking=True, timeout=-1):
        self.acquire_calls += 1

        if blocking:
            raise AssertionError("blocking=True면 풀릴 때까지 기다린다! 바로 거절해야 함")

        return self.free

    def release(self):
        raise AssertionError("잠그지 못했는데 release를 부름")


class BrokenStore(OrderStore):
    """start()가 실패하는 저장소 (DB 디스크가 가득 찬 상황)"""

    def start(self):
        raise RuntimeError("디스크 가득")


@pytest.fixture
def store():
    return OrderStore()


@pytest.fixture
def make_client(store):
    def _make(bake=ok_bake):
        app = create_app(store, KEY, bake=bake)
        return app, TestClient(app)

    return _make


# -- B1. 읽기 메뉴 --

def test_b1_health_degraded_when_no_orders(make_client):
    _, client = make_client()

    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["service"] == "pizza"
    assert body["status"] == "degraded"
    assert body["last_order"] is None


def test_b1_health_ok_after_done(store, make_client):
    order_id = store.start()
    store.finish(order_id, "페퍼로니 완성")
    _, client = make_client()

    response = client.get("/health")

    body = response.json()
    assert body["status"] == "ok"
    assert body["last_order"] == {
        "id": 1,
        "status": "done",
        "summary": "페퍼로니 완성",
    }
    assert '"status":"ok"' in response.text


def test_b1_health_failed_with_message(store, make_client):
    order_id = store.start()
    store.fail(order_id, "OvenError", "오븐 과열")
    _, client = make_client()

    body = client.get("/health").json()

    assert body["status"] == "degraded"
    assert body["last_order"]["status"] == "failed"
    assert body["last_order"]["summary"] == "[OvenError] 오븐 과열"


def test_b1_health_failed_without_message(store, make_client):
    order_id = store.start()
    store.fail(order_id, "KeyError", None)
    _, client = make_client()

    body = client.get("/health").json()

    assert body["last_order"]["summary"] == "[KeyError]"


def test_b1_health_ignores_order_still_baking(store, make_client):
    first = store.start()
    store.finish(first, "페퍼로니 완성")
    store.start()                       # 2번은 아직 굽는 중
    _, client = make_client()

    body = client.get("/health").json()

    assert body["status"] == "ok"
    assert body["last_order"]["id"] == 1


def test_b1_get_order_found_missing_and_wrong_type(store, make_client):
    order_id = store.start()
    store.finish(order_id, "페퍼로니 완성")
    _, client = make_client()

    response = client.get("/orders/1")
    assert response.status_code == 200
    assert response.json()["summary"] == "페퍼로니 완성"

    response = client.get("/orders/999")
    assert response.status_code == 404
    assert response.json()["detail"]        # 설명 글자가 있어야 함

    response = client.get("/orders/abc")
    assert response.status_code == 422


def test_b1_list_orders_newest_first(store, make_client):
    for _ in range(3):
        store.start()
    _, client = make_client()

    runs = client.get("/orders").json()
    ids = []
    for order in runs:
        ids.append(order["id"])
    assert ids == [3, 2, 1]

    runs = client.get("/orders", params={"limit": 2}).json()
    ids = []
    for order in runs:
        ids.append(order["id"])
    assert ids == [3, 2]


def test_b1_list_orders_default_is_10(store, make_client):
    for _ in range(12):
        store.start()
    _, client = make_client()

    runs = client.get("/orders").json()

    assert len(runs) == 10


def test_b1_list_orders_limit_bounds(make_client):
    _, client = make_client()

    assert client.get("/orders", params={"limit": 0}).status_code == 422
    assert client.get("/orders", params={"limit": 51}).status_code == 422
    assert client.get("/orders", params={"limit": 1}).status_code == 200
    assert client.get("/orders", params={"limit": 50}).status_code == 200


# -- B2. 주문 받기 POST /orders --

def test_b2_app_has_real_lock(make_client):
    app, _ = make_client()

    assert isinstance(app.state.oven_lock, type(threading.Lock()))
    assert app.state.oven_lock.locked() is False


def test_b2_requires_staff_key(store, make_client):
    _, client = make_client()

    assert client.post("/orders").status_code == 401

    response = client.post(
        "/orders",
        headers={"X-Staff-Key": "wrong"},
    )
    assert response.status_code == 401

    assert store.orders == []               # 주문이 만들어지면 안 됨


def test_b2_uses_compare_digest():
    source = inspect.getsource(q1_app.create_app)

    assert "secrets.compare_digest(" in source


def test_b2_accepts_and_bakes(make_client):
    app, client = make_client()

    response = client.post("/orders", headers=GOOD)

    assert response.status_code == 202
    assert response.json() == {
        "order_id": 1,
        "status": "baking",
    }

    # TestClient는 백그라운드 작업까지 끝낸 뒤 돌아온다
    order = client.get("/orders/1").json()
    assert order["status"] == "done"
    assert order["summary"] == "페퍼로니 완성"

    assert app.state.oven_lock.locked() is False


def test_b2_busy_returns_409_without_waiting(store, make_client):
    app, client = make_client()
    app.state.oven_lock = FakeLock(free=False)

    response = client.post("/orders", headers=GOOD)

    assert response.status_code == 409
    assert store.orders == []


def test_b2_key_checked_before_lock(make_client):
    app, client = make_client()
    fake = FakeLock(free=False)
    app.state.oven_lock = fake

    response = client.post("/orders")

    assert response.status_code == 401      # 409가 아니라 401
    assert fake.acquire_calls == 0          # 키가 없으면 자물쇠는 건드리지도 않는다


def test_b2_lock_released_after_bake_fails(make_client):
    app, client = make_client(bake=oven_broken_bake)

    response = client.post("/orders", headers=GOOD)
    assert response.status_code == 202

    order = client.get("/orders/1").json()
    assert order["status"] == "failed"
    assert order["error_message"] == "오븐 과열"

    assert app.state.oven_lock.locked() is False
    assert client.post("/orders", headers=GOOD).status_code == 202


def test_b2_lock_released_when_start_fails():
    app = create_app(BrokenStore(), KEY, bake=ok_bake)
    client = TestClient(app, raise_server_exceptions=False)

    response = client.post("/orders", headers=GOOD)

    assert response.status_code == 500
    assert app.state.oven_lock.locked() is False


def test_b2_start_error_is_raised_again():
    app = create_app(BrokenStore(), KEY, bake=ok_bake)
    client = TestClient(app)     # 서버 안의 에러를 그대로 테스트로 던진다

    # 원래 에러(RuntimeError "디스크 가득")가 그대로 올라와야 한다
    # 에러를 삼키면 엉뚱한 UnboundLocalError가 대신 올라온다
    with pytest.raises(RuntimeError, match="디스크 가득"):
        client.post("/orders", headers=GOOD)


def test_b2_many_orders_in_a_row(make_client):
    _, client = make_client()

    for expected_id in [1, 2, 3]:
        response = client.post("/orders", headers=GOOD)
        assert response.status_code == 202
        assert response.json()["order_id"] == expected_id


# -- B3. 내가 쓰는 요청 시나리오 --

def headers_for(key):
    if key is None:
        return {}
    if key == "good":
        return GOOD
    return {"X-Staff-Key": "wrong-key"}


def test_b3_rows_have_right_shape():
    assert len(MY_REQUESTS) >= 8

    for row in MY_REQUESTS:
        assert len(row) == 4, f"한 줄은 (method, path, key, 정답코드): {row}"

        method, path, key, expected = row
        assert method in ("GET", "POST"), row
        assert path.startswith("/"), row
        assert key in (None, "good", "wrong"), row
        assert isinstance(expected, int), row


def test_b3_covers_required_cases():
    codes = set()
    for _, _, _, expected in MY_REQUESTS:
        codes.add(expected)
    assert {200, 202, 401, 404, 422} <= codes

    keys_with_401 = set()
    for method, _, key, expected in MY_REQUESTS:
        if method == "POST" and expected == 401:
            keys_with_401.add(key)
    assert keys_with_401 == {None, "wrong"}, "키 없음 401, 틀린 키 401 둘 다"

    has_type_422 = False
    has_limit_422 = False
    for _, path, _, expected in MY_REQUESTS:
        if expected != 422:
            continue
        if "limit=" in path:
            has_limit_422 = True
        elif path.startswith("/orders/"):
            has_type_422 = True
    assert has_type_422, "/orders/숫자아님 → 422 줄이 필요"
    assert has_limit_422, "limit 범위 밖 → 422 줄이 필요"


def test_b3_same_path_404_then_200():
    first_404 = {}
    found = False

    for index, (method, path, _, expected) in enumerate(MY_REQUESTS):
        if method != "GET":
            continue
        if expected == 404 and path not in first_404:
            first_404[path] = index
        if expected == 200 and path in first_404:
            found = True

    assert found, "같은 주소가 처음엔 404, 주문 뒤에는 200인 흐름이 필요"


def test_b3_expectations_match_app(make_client):
    assert MY_REQUESTS, "MY_REQUESTS가 비어 있음"
    _, client = make_client()

    for number, (method, path, key, expected) in enumerate(MY_REQUESTS, start=1):
        response = client.request(
            method,
            path,
            headers=headers_for(key),
        )
        assert response.status_code == expected, f"{number}번째 줄: {method} {path}"
