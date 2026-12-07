"""
시험 7회차 자동 채점기 - 수정 금지!

새로 나오는 문법:
    textwrap.dedent(글자)
        -> 여러 줄 글자의 '공통 들여쓰기'를 없애 준다 (테스트용 유닛 파일을 보기 좋게 쓰려고)
    ipaddress.ip_network("192.168.219.0/24")
        -> 주소 범위 (채점기도 범위 판정에 사용)
"""
import ipaddress
import textwrap

from q1_parse_unit import exec_args, parse_unit
from q2_check_unit import check_service
from q3_firewall import MY_CASES, SERVER_RULES, is_allowed, rule_matches

UVICORN = "/home/mung0722/homeserver/lms-api/.venv/bin/uvicorn"


def unit(text):
    return textwrap.dedent(text)


def good_api():
    return {
        "Unit": {
            "Description": "LMS API",
            "After": "network-online.target",
        },
        "Service": {
            "User": "mung0722",
            "WorkingDirectory": "/home/mung0722/homeserver/lms-api",
            "ExecStart": UVICORN + " app.main:build_app --factory",
            "Restart": "on-failure",
        },
        "Install": {
            "WantedBy": "multi-user.target",
        },
    }


def good_sync():
    return {
        "Unit": {
            "Description": "Ask LMS API to sync once",
        },
        "Service": {
            "Type": "oneshot",
            "EnvironmentFile": "/home/mung0722/homeserver/lms-api/.env",
            "ExecStart": "/usr/bin/curl -fsS -X POST http://127.0.0.1:8001/sync",
        },
    }


# -- B1. 유닛 파일 읽기 --

def test_b1_basic_file():
    text = unit("""
        [Unit]
        Description=LMS API

        [Service]
        User=mung0722
        Restart=on-failure

        [Install]
        WantedBy=multi-user.target
    """)

    assert parse_unit(text) == {
        "Unit": {"Description": "LMS API"},
        "Service": {"User": "mung0722", "Restart": "on-failure"},
        "Install": {"WantedBy": "multi-user.target"},
    }


def test_b1_empty_text():
    assert parse_unit("") == {}


def test_b1_comments_and_blank_lines_are_skipped():
    text = unit("""
        # 맨 앞 주석
        [Service]
            # 들여쓴 주석도 주석
        ; 세미콜론도 주석

        User=mung0722
    """)

    assert parse_unit(text) == {
        "Service": {"User": "mung0722"},
    }


def test_b1_inline_comment_stays_in_value():
    text = unit("""
        [Service]
        RestartSec=5   # 5초 기다림
    """)

    assert parse_unit(text)["Service"]["RestartSec"] == "5   # 5초 기다림"


def test_b1_spaces_around_equal_sign_and_equal_in_value():
    text = unit("""
        [Service]
        User = mung0722
        Environment=MODE=prod
    """)

    service = parse_unit(text)["Service"]

    assert service["User"] == "mung0722"
    assert service["Environment"] == "MODE=prod"


def test_b1_lines_without_equal_or_before_section_are_ignored():
    text = unit("""
        Description=섹션 밖이라 무시
        [Service]
        이건 설정이 아님
        User=mung0722
    """)

    assert parse_unit(text) == {
        "Service": {"User": "mung0722"},
    }


def test_b1_same_section_twice_is_merged():
    text = unit("""
        [Service]
        User=mung0722
        [Install]
        WantedBy=multi-user.target
        [Service]
        Restart=on-failure
    """)

    assert parse_unit(text)["Service"] == {
        "User": "mung0722",
        "Restart": "on-failure",
    }


def test_b1_exec_args_normal():
    units = {
        "Service": {
            "ExecStart": UVICORN + " app.main:build_app --factory --port 8001",
        },
    }

    assert exec_args(units) == [
        UVICORN,
        "app.main:build_app",
        "--factory",
        "--port",
        "8001",
    ]


def test_b1_exec_args_broken_two_lines():
    # 첫 실패 때의 그 파일: ExecStart가 두 줄로 나뉨
    text = unit(f"""
        [Service]
        ExecStart={UVICORN}
        app.main:build_app --factory --host 0.0.0.0 --port 8001
    """)

    assert exec_args(parse_unit(text)) == [UVICORN]     # APP이 빠졌다!


def test_b1_exec_args_missing():
    assert exec_args({"Service": {"User": "mung0722"}}) == []
    assert exec_args({"Unit": {"Description": "x"}}) == []
    assert exec_args({}) == []


# -- B2. 유닛 파일 검사기 --

def test_b2_good_files_have_no_problems():
    assert check_service(good_api()) == []
    assert check_service(good_sync()) == []


def test_b2_no_service_section():
    units = good_api()
    del units["Service"]

    assert check_service(units) == ["[Service] 칸 없음"]


def test_b2_missing_exec_start():
    units = good_api()
    del units["Service"]["ExecStart"]

    assert check_service(units) == ["ExecStart 없음"]


def test_b2_relative_exec_start():
    units = good_api()
    units["Service"]["ExecStart"] = "uv run uvicorn app.main:build_app --factory"

    assert check_service(units) == ["ExecStart는 절대 경로여야 함"]


def test_b2_inline_comment_found_in_any_section():
    units = good_api()
    units["Unit"]["Description"] = "LMS API   # 설명"

    assert check_service(units) == ["줄 중간 주석: Description"]


def test_b2_inline_comment_on_restart_breaks_it():
    units = good_api()
    units["Service"]["Restart"] = "on-failure   # 죽으면 다시"

    assert check_service(units) == [
        "줄 중간 주석: Restart",
        "Restart=on-failure 없음",
    ]


def test_b2_restart_always_is_not_on_failure():
    units = good_api()
    units["Service"]["Restart"] = "always"

    assert check_service(units) == ["Restart=on-failure 없음"]


def test_b2_server_missing_three_things_in_order():
    units = good_api()
    del units["Service"]["WorkingDirectory"]
    del units["Service"]["Restart"]
    del units["Install"]

    assert check_service(units) == [
        "WorkingDirectory 없음",
        "Restart=on-failure 없음",
        "WantedBy 없음",
    ]


def test_b2_install_without_wanted_by():
    units = good_api()
    units["Install"] = {}

    assert check_service(units) == ["WantedBy 없음"]


def test_b2_oneshot_does_not_need_server_settings():
    units = good_sync()
    units["Service"]["ExecStart"] = "curl -fsS -X POST http://127.0.0.1:8001/sync"

    # oneshot이라 WorkingDirectory, Restart, WantedBy는 검사하지 않는다
    assert check_service(units) == ["ExecStart는 절대 경로여야 함"]


def test_b2_all_problems_together_in_order():
    units = {
        "Unit": {"Description": "망가진 서비스 # 주석"},
        "Service": {"ExecStart": "uvicorn app.main:app"},
    }

    assert check_service(units) == [
        "ExecStart는 절대 경로여야 함",
        "줄 중간 주석: Description",
        "WorkingDirectory 없음",
        "Restart=on-failure 없음",
        "WantedBy 없음",
    ]


# -- B3. 방화벽 경비원 --

def packet(interface, source, port):
    return {
        "interface": interface,
        "source": source,
        "port": port,
    }


def test_b3_rule_interface_and_port():
    rule = {"interface": "tailscale0", "source": None, "port": None}

    assert rule_matches(rule, packet("tailscale0", "100.1.2.3", 8001)) is True
    assert rule_matches(rule, packet("tailscale0", "100.1.2.3", 22)) is True
    assert rule_matches(rule, packet("wlan0", "100.1.2.3", 8001)) is False

    rule = {"interface": None, "source": None, "port": 22}

    assert rule_matches(rule, packet("wlan0", "8.8.8.8", 22)) is True
    assert rule_matches(rule, packet("wlan0", "8.8.8.8", 23)) is False


def test_b3_rule_source_network():
    rule = {"interface": None, "source": "192.168.219.0/24", "port": None}

    assert rule_matches(rule, packet("wlan0", "192.168.219.1", 22)) is True
    assert rule_matches(rule, packet("wlan0", "192.168.219.255", 22)) is True
    assert rule_matches(rule, packet("wlan0", "192.168.220.1", 22)) is False


def test_b3_rule_source_is_not_text_prefix():
    # 글자 앞부분 비교(startswith)로는 틀리는 경우
    rule = {"interface": None, "source": "10.0.0.0/8", "port": None}

    assert rule_matches(rule, packet("wlan0", "10.200.1.1", 22)) is True

    rule = {"interface": None, "source": "192.168.1.0/24", "port": None}

    assert rule_matches(rule, packet("wlan0", "192.168.10.5", 22)) is False


def test_b3_loopback_always_allowed():
    assert is_allowed([], packet("lo", "127.0.0.1", 8001)) is True


def test_b3_default_deny():
    assert is_allowed([], packet("wlan0", "192.168.219.20", 22)) is False


def test_b3_server_rules_table():
    table = [
        (packet("wlan0", "192.168.219.20", 22), True),
        (packet("wlan0", "192.168.219.20", 8001), False),
        (packet("tailscale0", "100.86.109.23", 8001), True),
        (packet("tailscale0", "100.86.109.23", 3001), True),
        (packet("lo", "127.0.0.1", 8001), True),
        (packet("wlan0", "203.0.113.7", 22), False),
        (packet("wlan0", "203.0.113.7", 8001), False),
    ]

    for number, (p, expected) in enumerate(table, start=1):
        assert is_allowed(SERVER_RULES, p) is expected, f"{number}번: {p}"


LAN = ipaddress.ip_network("192.168.219.0/24")


def category(interface, source, port):
    if interface == "lo":
        return "lo"
    if interface == "tailscale0":
        return "tailscale"
    if ipaddress.ip_address(source) in LAN:
        if port == 22:
            return "lan22"
        return "lan_other"
    return "outside"


TRUTH = {
    "lo": True,
    "tailscale": True,
    "lan22": True,
    "lan_other": False,
    "outside": False,
}


def test_b3_my_cases_shape():
    assert len(MY_CASES) >= 6

    for row in MY_CASES:
        assert len(row) == 4, f"한 줄은 (interface, source, port, 정답): {row}"

        interface, source, port, expected = row
        assert isinstance(interface, str), row
        assert isinstance(source, str), row
        assert isinstance(port, int), row
        assert isinstance(expected, bool), row


def test_b3_my_cases_cover_every_door():
    seen = set()
    for interface, source, port, _ in MY_CASES:
        seen.add(category(interface, source, port))

    for name in TRUTH:
        assert name in seen, f"'{name}' 경우가 MY_CASES에 없음"


def test_b3_my_cases_answers_are_right():
    assert MY_CASES, "MY_CASES가 비어 있음"

    for interface, source, port, expected in MY_CASES:
        name = category(interface, source, port)
        assert expected is TRUTH[name], f"{interface} {source}:{port} 의 정답이 틀림"


def test_b3_my_cases_match_my_code():
    assert MY_CASES, "MY_CASES가 비어 있음"

    for interface, source, port, expected in MY_CASES:
        p = packet(interface, source, port)
        assert is_allowed(SERVER_RULES, p) is expected, f"{p}"
