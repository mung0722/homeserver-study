"""
기초 연습 03 자동 채점기 - 수정 금지!

문제 파일을 테스트 안에서 하나씩 불러온다. (한 파일이 깨져도 나머지는 채점됨)
시간을 재는 문제가 있어서, 너무 오래 걸리면 3초에서 끊고 실패로 본다.
"""
import asyncio
import dataclasses
import importlib
import time

import pytest


def load(name):
    return importlib.import_module(name)


def run(coro, limit=3.0):
    # 비동기 함수를 돌리고 (결과, 걸린 초) 를 돌려준다. limit 초가 넘으면 실패
    async def main():
        return await asyncio.wait_for(coro, limit)

    started = time.monotonic()
    result = asyncio.run(main())
    elapsed = time.monotonic() - started
    return result, elapsed


# -- Q1. 카페 직원 --

def test_q1_make_tea():
    q1 = load("q1_cafe")

    result, elapsed = run(q1.make_tea("라떼", 0.2))

    assert result == "라떼 완료"
    assert elapsed >= 0.18, "seconds 초를 기다려야 한다 (await asyncio.sleep)"


def test_q1_one_by_one_is_in_order_and_slow():
    q1 = load("q1_cafe")
    orders = [("A", 0.2), ("B", 0.2), ("C", 0.2)]

    result, elapsed = run(q1.one_by_one(orders))

    assert result == ["A 완료", "B 완료", "C 완료"]
    assert elapsed >= 0.55, f"하나씩이면 0.6초 근처여야 함 (걸린 시간 {elapsed:.2f}초)"


def test_q1_all_at_once_is_fast():
    q1 = load("q1_cafe")
    orders = [("A", 0.2), ("B", 0.2), ("C", 0.2)]

    result, elapsed = run(q1.all_at_once(orders))

    assert result == ["A 완료", "B 완료", "C 완료"]
    assert elapsed < 0.4, f"한꺼번에면 0.2초 근처여야 함 (걸린 시간 {elapsed:.2f}초)"


def test_q1_all_at_once_keeps_order_not_finish_order():
    q1 = load("q1_cafe")
    orders = [("느린 것", 0.3), ("빠른 것", 0.05)]

    result, _ = run(q1.all_at_once(orders))

    assert result == ["느린 것 완료", "빠른 것 완료"], "끝난 순서가 아니라 주문 순서"


def test_q1_empty_orders():
    q1 = load("q1_cafe")

    assert run(q1.one_by_one([]))[0] == []
    assert run(q1.all_at_once([]))[0] == []


# -- Q2. 시간 제한 --

def test_q2_ask_ok():
    q2 = load("q2_timeout")

    result, _ = run(q2.ask(0.05, limit=0.5))

    assert result == "ok"


def test_q2_ask_gives_up_on_time():
    q2 = load("q2_timeout")

    result, elapsed = run(q2.ask(5, limit=0.2))

    assert result == "시간 초과"
    assert elapsed < 1.0, "5초를 다 기다리지 말고 limit 에서 끊어야 함"


def test_q2_ask_many_together():
    q2 = load("q2_timeout")

    result, elapsed = run(q2.ask_many([0.05, 5, 5, 5], limit=0.3))

    assert result == ["ok", "시간 초과", "시간 초과", "시간 초과"]
    assert elapsed < 0.7, f"한꺼번에면 0.3초 근처, 하나씩이면 1초 (걸린 시간 {elapsed:.2f}초)"


def test_q2_ask_many_empty():
    q2 = load("q2_timeout")

    assert run(q2.ask_many([], limit=0.3))[0] == []


# -- Q3. 위에서부터 거르기 --

def test_q3_no_connection():
    judge = load("q3_judge").judge

    assert judge(None) == {"status": "down", "detail": "연결 실패"}


def test_q3_not_200():
    judge = load("q3_judge").judge

    assert judge({"code": 404, "body": {"detail": "Not Found"}}) == {"status": "down", "detail": "HTTP 404"}
    assert judge({"code": 500, "body": {"status": "ok"}}) == {"status": "down", "detail": "HTTP 500"}


def test_q3_code_is_checked_before_body():
    judge = load("q3_judge").judge

    # 코드도 틀리고 body 도 글자 → 2번에서 먼저 걸려야 한다
    assert judge({"code": 502, "body": "<html>bad gateway</html>"}) == {"status": "down", "detail": "HTTP 502"}


def test_q3_body_not_dict():
    judge = load("q3_judge").judge

    assert judge({"code": 200, "body": "<html>hi</html>"}) == {"status": "down", "detail": "JSON 아님"}
    assert judge({"code": 200, "body": [1, 2, 3]}) == {"status": "down", "detail": "JSON 아님"}


def test_q3_unknown_status_is_down():
    judge = load("q3_judge").judge

    assert judge({"code": 200, "body": {"status": "OK"}}) == {"status": "down", "detail": "알 수 없는 상태"}
    assert judge({"code": 200, "body": {"hello": "world"}}) == {"status": "down", "detail": "알 수 없는 상태"}


def test_q3_ok_and_degraded_are_passed_through():
    judge = load("q3_judge").judge

    assert judge({"code": 200, "body": {"status": "ok", "last_job": {"status": "success"}}}) == {
        "status": "ok",
        "detail": {"status": "success"},
    }
    assert judge({"code": 200, "body": {"status": "degraded"}}) == {
        "status": "degraded",
        "detail": None,
    }


# -- Q4. [] vs .get --

def test_q4_defaults():
    make_service = load("q4_keys").make_service

    assert make_service({"name": "LMS", "url": "http://x/health"}) == {
        "name": "LMS",
        "url": "http://x/health",
        "timeout": 3.0,
        "tags": [],
    }


def test_q4_keeps_given_values():
    make_service = load("q4_keys").make_service

    entry = {"name": "날씨", "url": "http://y/health", "timeout": 1.5, "tags": ["외부"]}

    assert make_service(entry) == entry


def test_q4_missing_required_raises():
    make_service = load("q4_keys").make_service

    with pytest.raises(KeyError):
        make_service({"name": "LMS"})

    with pytest.raises(KeyError):
        make_service({"url": "http://x/health"})


def test_q4_load_all():
    load_all = load("q4_keys").load_all

    good = [
        {"name": "A", "url": "http://a"},
        {"name": "B", "url": "http://b", "timeout": 1.0},
    ]
    assert load_all(good) == [
        {"name": "A", "url": "http://a", "timeout": 3.0, "tags": []},
        {"name": "B", "url": "http://b", "timeout": 1.0, "tags": []},
    ]
    assert load_all([]) == []

    with pytest.raises(KeyError):
        load_all([{"name": "A", "url": "http://a"}, {"name": "B"}])


# -- Q5. 얼린 dataclass --

def test_q5_point_is_frozen_dataclass():
    Point = load("q5_frozen").Point

    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(2, 1)

    p = Point(1, 2)
    with pytest.raises(dataclasses.FrozenInstanceError):
        p.x = 5


def test_q5_moved_makes_new_point():
    q5 = load("q5_frozen")

    p = q5.Point(1, 2)
    q = q5.moved(p, 10, -2)

    assert q == q5.Point(11, 0)
    assert p == q5.Point(1, 2), "원래 점은 그대로여야 한다"

    # 넘겨받은 point 를 써야 한다 (Point(1, 2) 로 고정하면 여기서 걸린다)
    r = q5.Point(5, 7)
    assert q5.moved(r, 1, 1) == q5.Point(6, 8), "넘겨받은 point 에서 옮겨야 한다"
    assert q5.moved(r, -5, 0) == q5.Point(0, 7)
    assert r == q5.Point(5, 7), "원래 점은 그대로여야 한다"


# -- Q6. create_task --

def test_q6_counts_while_working():
    q6 = load("q6_helper")

    result, elapsed = run(q6.work_while_counting(0.35, 0.1))

    assert 3 <= result <= 5, f"0.35초 동안 0.1초마다 → 4 근처 (받은 값 {result})"
    assert elapsed < 1.0


def test_q6_helper_is_stopped():
    q6 = load("q6_helper")

    async def main():
        count = await q6.work_while_counting(0.15, 0.05)
        await asyncio.sleep(0.05)          # 취소가 끝날 시간
        others = []
        for task in asyncio.all_tasks():
            if task is not asyncio.current_task():
                others.append(task)
        return count, others

    (count, others), _ = run(main())

    assert isinstance(count, int) and count >= 1, "센 횟수를 return 해야 한다"
    assert others == [], "일이 끝나면 helper.cancel() 로 아르바이트생을 멈춰야 한다"
