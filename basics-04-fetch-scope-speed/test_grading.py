"""
기초 연습 04 자동 채점기 - 수정 금지!

Python 문제는 함수를 직접 불러서 채점한다.
JavaScript 문제는 진짜 브라우저(Playwright)를 띄워서, 내 .js 파일을 실행해 보고 채점한다.
"""
import importlib
import json
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent

# 채점용 가짜 사이트 주소 (인터넷에 나가지 않는다. 아래에서 브라우저가 가로챈다)
SITE = "http://study.test"


def load(name):
    return importlib.import_module(name)


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        yield browser
        browser.close()


def open_page(browser, js_file, body=""):
    """가짜 사이트를 열고 내 .js 파일을 실행한다. (page, 브라우저 에러 목록)을 돌려준다."""
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(f"{error.name}: {error.message}"))

    script = (HERE / js_file).read_text(encoding="utf-8")
    html = f"<!DOCTYPE html><meta charset='utf-8'><body>{body}</body>"

    def serve(route):
        path = route.request.url.removeprefix(SITE)

        if path == "/":
            route.fulfill(body=html, content_type="text/html; charset=utf-8")
        elif path == "/app.js":
            route.fulfill(body=script, content_type="text/javascript; charset=utf-8")
        elif path == "/ok":
            route.fulfill(status=200, json={"status": "ok"})
        elif path == "/degraded":
            route.fulfill(status=200, json={"status": "degraded"})
        elif path == "/broken":
            # 본문은 ok 인 척하지만 상태 번호는 500
            route.fulfill(status=500, json={"status": "ok"})
        elif path == "/missing":
            route.fulfill(status=404, json={"detail": "없음"})
        elif path == "/off":
            # 서버가 꺼진 것처럼 연결 자체를 끊는다
            route.abort()
        else:
            route.fulfill(status=404, body="")

    page.route(f"{SITE}/**", serve)
    page.goto(f"{SITE}/")
    page.add_script_tag(url=f"{SITE}/app.js")
    page.wait_for_timeout(100)
    return page, errors


def call(page, code):
    """브라우저 안에서 JavaScript 를 실행하고 결과를 돌려준다."""
    return page.evaluate(code)


# -- Q1. fetch 는 500 이어도 성공 --

def test_q1_get_json_returns_data(browser):
    page, errors = open_page(browser, "q1_fetch.js")

    result = call(page, "getJson('/ok')")

    assert errors == []
    assert result == {"status": "ok"}, "200 이면 JSON 을 돌려줘야 한다 (await response.json())"


def test_q1_get_json_throws_on_500(browser):
    page, errors = open_page(browser, "q1_fetch.js")

    message = call(page, """async () => {
        try {
            await getJson('/broken');
            return "에러가 안 났음";
        } catch (error) {
            return error.message;
        }
    }""")

    assert message == "HTTP 500", "500 이면 Error(`HTTP ${response.status}`) 를 던져야 한다 (본문이 ok 여도!)"


def test_q1_get_json_throws_on_404(browser):
    page, errors = open_page(browser, "q1_fetch.js")

    message = call(page, """async () => {
        try {
            await getJson('/missing');
            return "에러가 안 났음";
        } catch (error) {
            return error.message;
        }
    }""")

    assert message == "HTTP 404"


def test_q1_check_server(browser):
    page, errors = open_page(browser, "q1_fetch.js")

    assert call(page, "checkServer('/ok')") == "ok"
    assert call(page, "checkServer('/degraded')") == "degraded"
    assert call(page, "checkServer('/broken')") == "연결 안 됨", "500 은 '대답은 했지만 괜찮지 않음'"
    assert call(page, "checkServer('/off')") == "연결 안 됨", "fetch 자체가 실패해도 catch 로 와야 한다"
    assert errors == []


# -- Q2. 함수 밖 코드 --

Q2_BODY = '<p id="count">-</p><p id="total">-</p>'


def test_q2_loads_without_error(browser):
    page, errors = open_page(browser, "q2_scope.js", Q2_BODY)

    assert errors == [], f"파일을 읽자마자 에러가 났다: {errors}"


def test_q2_shows_count_and_total(browser):
    page, errors = open_page(browser, "q2_scope.js", Q2_BODY)

    assert page.text_content("#count") == "3개", "맨 아래 '시작'에서 showCount 를 불렀나?"
    assert page.text_content("#total") == "합계 10", "합계 줄을 showCount 안으로 옮겼나?"


def test_q2_show_count_uses_given_data(browser):
    page, errors = open_page(browser, "q2_scope.js", Q2_BODY)

    call(page, "showCount({ count: 7, total: 42 })")

    assert page.text_content("#count") == "7개"
    assert page.text_content("#total") == "합계 42", "합계도 매개변수 data 로 보여 줘야 한다"


# -- Q3. 네트워크 속도 --

def test_q3_sum_real():
    q3 = load("q3_speed")
    cards = {
        "lo": 999,
        "tailscale0": 50,
        "docker0": 7,
        "enp1s0": 10,
        "wlp2s0": 20,
        "eth0": 3,
    }

    assert q3.sum_real(cards) == 33
    assert q3.sum_real({}) == 0


def test_q3_speed():
    q3 = load("q3_speed")

    assert q3.speed(20000, 70000, 10) == 5000
    assert q3.speed(9000, 100, 5) == 0, "총량이 줄면(랜카드 다시 꽂음) 0"
    assert q3.speed(1000, 2000, 0) == 0, "0 초로 나누면 안 된다"


def test_q3_speeds_from_samples():
    q3 = load("q3_speed")
    samples = [
        (0, 1000),
        (5, 6000),
        (10, 6000),
        (15, 16000),
    ]

    assert q3.speeds_from_samples(samples) == [1000, 0, 2000], "'전 샘플'을 반복문 밖에서 기억했나?"
    assert q3.speeds_from_samples([(0, 1000)]) == []
    assert q3.speeds_from_samples([]) == []


def test_q3_format_speed():
    q3 = load("q3_speed")

    assert q3.format_speed(5000) == "4.9 KB/s"
    assert q3.format_speed(0) == "0.0 KB/s"
    assert q3.format_speed(3 * 1024 * 1024) == "3.0 MB/s"


# -- Q4. textContent --

def test_q4_shows_html_as_plain_text(browser):
    page, errors = open_page(browser, "q4_text.js", '<p id="box"></p>')

    call(page, "showMessage('box', '<b>굵게</b>')")

    assert page.text_content("#box") == "<b>굵게</b>", "글자 그대로 보여야 한다"
    assert page.locator("#box b").count() == 0, "<b> 가 진짜 HTML 로 만들어졌다 -> innerHTML 을 쓰고 있다"


def test_q4_blocks_xss(browser):
    page, errors = open_page(browser, "q4_text.js", '<p id="box"></p>')

    call(page, """showMessage('box', '<img src="x" onerror="window.hacked = true">')""")
    page.wait_for_timeout(300)

    assert call(page, "window.hacked === true") is False, "남이 쓴 코드가 실행됐다 (XSS)"
