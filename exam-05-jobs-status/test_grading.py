"""
시험 5회차 자동 채점기 - 수정 금지!

새로 나오는 문법:
    dataclasses.fields(클래스)
        -> dataclass의 필드 목록 (이름 순서 확인용)
    dataclasses.is_dataclass(클래스)
        -> dataclass로 만든 클래스면 True
"""
import dataclasses
from datetime import datetime, timedelta, timezone

import pytest

import q1_watering
from helpers import PumpError, SensorError
from q1_watering import WaterResult, run_watering
from q2_record import execute_and_record
from q3_status import DRY_AFTER, MY_CASES, compute_status

KST = timezone(timedelta(hours=9))
NOW = datetime(2026, 11, 29, 20, 0, tzinfo=KST)


# -- 채점용 가짜들 --

class FakePump:
    """water(이름)이 불린 순서를 기록. broken에 든 이름은 False를 돌려준다."""

    def __init__(self, broken=()):
        self.broken = set(broken)
        self.watered = []

    def water(self, name):
        self.watered.append(name)
        return name not in self.broken


class PumpCounter:
    """pump_factory 역할. 몇 번 불렸는지 센다."""

    def __init__(self, pump):
        self.pump = pump
        self.calls = 0

    def __call__(self):
        # __call__: 객체를 함수처럼 counter() 로 부를 수 있게 해 주는 특별한 메서드
        self.calls += 1
        return self.pump


def must_not_make_pump():
    raise AssertionError("펌프를 만들면 안 됨")


@pytest.fixture
def reports(monkeypatch):
    """send_report를 가짜로 바꿔 끼우고, 보낸 메시지를 모아 둔다."""
    sent = []

    def fake_report(message):
        sent.append(message)

    monkeypatch.setattr("q1_watering.send_report", fake_report)
    return sent


# -- B1. 물주기 1회 실행 --

def test_b1_water_result_is_frozen_dataclass():
    assert dataclasses.is_dataclass(WaterResult)

    names = []
    for f in dataclasses.fields(WaterResult):
        names.append(f.name)
    assert names == ["checked", "watered", "unreadable", "summary"]

    r = WaterResult(1, 1, 0, "가")
    assert r == WaterResult(checked=1, watered=1, unreadable=0, summary="가")
    with pytest.raises(dataclasses.FrozenInstanceError):
        r.watered = 5


def test_b1_send_report_imported_by_name():
    assert q1_watering.send_report.__module__ == "helpers"
    assert q1_watering.SensorError is SensorError


def test_b1_nothing_to_do(reports):
    def plants():
        return [], 0

    result = run_watering(plants, must_not_make_pump)

    assert result == WaterResult(0, 0, 0, "물 줄 식물 없음")
    assert reports == ["물 줄 식물 없음"]


def test_b1_waters_and_counts(reports):
    pump = FakePump(broken=["민트"])
    factory = PumpCounter(pump)

    def plants():
        return ["바질", "민트", "로즈마리"], 0

    result = run_watering(plants, factory)

    assert factory.calls == 1                         # 펌프는 딱 한 번
    assert pump.watered == ["바질", "민트", "로즈마리"]  # 순서대로 전부 시도
    assert result == WaterResult(3, 2, 0, "식물 3개 중 2개 물 줌")
    assert reports == ["식물 3개 중 2개 물 줌"]


def test_b1_sensor_error_after_watering(reports):
    pump = FakePump()

    def plants():
        return ["바질"], 2

    with pytest.raises(SensorError) as info:
        run_watering(plants, PumpCounter(pump))

    assert str(info.value) == "센서 2개를 읽지 못함"
    assert pump.watered == ["바질"]                   # 에러 '전에' 물은 줬어야 함
    assert reports == ["식물 1개 중 1개 물 줌"]         # 알림도 먼저


def test_b1_only_broken_sensors(reports):
    def plants():
        return [], 1

    with pytest.raises(SensorError):
        run_watering(plants, must_not_make_pump)      # 식물 0개면 펌프 안 만듦

    assert reports == ["식물 0개 중 0개 물 줌"]


# -- B2. 실행하고 기록하기 --

class FakeStore:
    def __init__(self):
        self.finished = []
        self.failed = []

    def finish(self, result):
        self.finished.append(result)

    def fail(self, error_type, message):
        self.failed.append((error_type, message))


def test_b2_success():
    store = FakeStore()
    calls = []

    def job():
        calls.append(1)
        return "결과"

    execute_and_record(store, job)

    assert calls == [1]                 # job은 딱 한 번
    assert store.finished == ["결과"]
    assert store.failed == []


@pytest.mark.parametrize(
    "error, expected",
    [
        (SensorError("센서 1개를 읽지 못함"), ("SensorError", "센서 1개를 읽지 못함")),
        (PumpError("펌프 막힘"), ("PumpError", "펌프 막힘")),
    ],
)
def test_b2_plant_error_keeps_message(error, expected):
    store = FakeStore()

    def job():
        raise error

    execute_and_record(store, job)      # 밖으로 에러가 나오면 여기서 테스트 실패

    assert store.failed == [expected]
    assert store.finished == []         # 실패 뒤 finish가 불리면 안 됨


def test_b2_unexpected_error_hides_message():
    store = FakeStore()

    def job():
        raise KeyError("비밀번호=1234")

    execute_and_record(store, job)

    assert store.failed == [("KeyError", None)]
    assert store.finished == []


# -- B3. 상태 판정 --

def ago(hours):
    return NOW - timedelta(hours=hours)


@pytest.mark.parametrize(
    "last, watered_at, expected",
    [
        ({"status": "success"}, ago(1), "ok"),
        ({"status": "failed"}, ago(1), "degraded"),
        ({"status": "success"}, ago(23.99), "ok"),
        ({"status": "success"}, ago(24), "degraded"),      # '이상' → 딱 24시간도 문제
        ({"status": "success"}, ago(24.01), "degraded"),
        ({"status": "success"}, None, "degraded"),
        (None, None, "degraded"),
        (None, ago(1), "ok"),                               # 기록 없어도 최근에 물 줬으면 ok
    ],
)
def test_b3_compute_status(last, watered_at, expected):
    assert compute_status(last, watered_at, NOW) == expected


def reference_status(last, hours):
    """채점기용 정답 규칙"""
    if last is not None and last["status"] == "failed":
        return "degraded"
    if hours is None:
        return "degraded"
    if timedelta(hours=hours) >= DRY_AFTER:
        return "degraded"
    return "ok"


def test_b3_my_cases_are_correct():
    assert len(MY_CASES) >= 5
    for last, hours, expected in MY_CASES:
        assert expected == reference_status(last, hours), (last, hours, expected)


def test_b3_my_cases_cover_boundary():
    hours_list = []
    for last, hours, expected in MY_CASES:
        if hours is not None:
            hours_list.append(hours)

    has_exact = 24 in hours_list
    has_below = False
    has_above = False
    for h in hours_list:
        if 23 <= h < 24:
            has_below = True
        if 24 < h <= 25:
            has_above = True

    assert has_exact, "24시간 '딱'인 줄이 없음"
    assert has_below, "24시간보다 '조금 적은'(23 이상 24 미만) 줄이 없음"
    assert has_above, "24시간보다 '조금 많은'(24 초과 25 이하) 줄이 없음"


def test_b3_my_cases_cover_last_run():
    has_failed = False
    has_none = False
    for last, hours, expected in MY_CASES:
        if last is None:
            has_none = True
        elif last["status"] == "failed":
            has_failed = True

    assert has_failed, "last_run이 failed인 줄이 없음"
    assert has_none, "last_run이 None인 줄이 없음"


def test_b3_my_cases_pass_your_function():
    assert len(MY_CASES) >= 5
    for last, hours, expected in MY_CASES:
        if hours is None:
            watered_at = None
        else:
            watered_at = ago(hours)
        assert compute_status(last, watered_at, NOW) == expected, (last, hours)
