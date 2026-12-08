"""
기초 연습 02 자동 채점기 - 수정 금지!

문제 파일을 테스트 안에서 하나씩 불러온다. (한 파일이 깨져도 나머지는 채점됨)
"""
import importlib


def load(name):
    return importlib.import_module(name)


# -- Q1. 찾으면 바로 return --

def test_q1_first_negative():
    first_negative = load("q1_first").first_negative

    assert first_negative([3, -1, -5]) == -1        # 처음 만난 것
    assert first_negative([0, 2, -7]) == -7
    assert first_negative([1, 2, 3]) is None
    assert first_negative([]) is None


def test_q1_zero_is_not_negative():
    first_negative = load("q1_first").first_negative

    assert first_negative([0, -3]) == -3
    assert first_negative([0]) is None


def test_q1_stops_at_first():
    first_negative = load("q1_first").first_negative

    class Spy(list):
        """몇 번째까지 꺼냈는지 세는 list"""

        def __iter__(self):
            for value in list.__iter__(self):
                self.seen = getattr(self, "seen", 0) + 1
                yield value

    nums = Spy([5, -1, 9, 9, 9])
    first_negative(nums)

    assert nums.seen == 2, "찾았으면 더 볼 필요 없이 바로 return"


def test_q1_has_negative():
    q1 = load("q1_first")

    assert q1.has_negative([1, -1]) is True
    assert q1.has_negative([1, 2]) is False
    assert q1.has_negative([]) is False


# -- Q2. .items()로 돌며 가장 큰 것 기억하기 --

def test_q2_basic():
    best_student = load("q2_best").best_student

    scores = {
        "민수": 80,
        "지수": 95,
        "철수": 70,
    }

    assert best_student(scores) == "지수"


def test_q2_first_wins_on_tie():
    best_student = load("q2_best").best_student

    assert best_student({"가": 90, "나": 90}) == "가"


def test_q2_zero_and_negative_scores():
    best_student = load("q2_best").best_student

    assert best_student({"가": -5, "나": -2}) == "나"
    assert best_student({"가": 0}) == "가"


def test_q2_empty():
    best_student = load("q2_best").best_student

    assert best_student({"가": 1}) == "가"
    assert best_student({}) is None


# -- Q3. 상자 안의 상자에서 안전하게 꺼내기 --

UNITS = {
    "Service": {
        "User": "mung0722",
        "Type": "oneshot",
    },
    "Install": {},
}


def test_q3_found():
    get_setting = load("q3_nested").get_setting

    assert get_setting(UNITS, "Service", "User") == "mung0722"


def test_q3_missing_key_or_section():
    get_setting = load("q3_nested").get_setting

    assert get_setting(UNITS, "Service", "Type") == "oneshot"
    assert get_setting(UNITS, "Service", "Restart") is None
    assert get_setting(UNITS, "Install", "WantedBy") is None
    assert get_setting(UNITS, "Unit", "Description") is None      # 칸 자체가 없음
    assert get_setting({}, "Service", "User") is None


def test_q3_has_setting():
    has_setting = load("q3_nested").has_setting

    assert has_setting(UNITS, "Service", "Type") is True
    assert has_setting(UNITS, "Install", "WantedBy") is False
    assert has_setting(UNITS, "Unit", "After") is False


# -- Q4. 도우미 함수 + 하나라도 맞으면 True --

RULES = [
    {"color": "red", "size": None},       # 빨간 건 크기 상관없이
    {"color": None, "size": "S"},         # S 사이즈는 색 상관없이
]


def item(color, size):
    return {"color": color, "size": size}


def test_q4_matches():
    matches = load("q4_rules").matches

    rule = {"color": "red", "size": None}
    assert matches(rule, item("red", "L")) is True
    assert matches(rule, item("red", "S")) is True
    assert matches(rule, item("blue", "L")) is False

    rule = {"color": "blue", "size": "M"}
    assert matches(rule, item("blue", "M")) is True
    assert matches(rule, item("blue", "L")) is False      # 둘 다 맞아야 함
    assert matches(rule, item("red", "M")) is False

    rule = {"color": None, "size": None}
    assert matches(rule, item("green", "XL")) is True     # 아무거나


def test_q4_is_allowed():
    is_allowed = load("q4_rules").is_allowed

    assert is_allowed(RULES, item("red", "L")) is True
    assert is_allowed(RULES, item("blue", "S")) is True
    assert is_allowed(RULES, item("blue", "L")) is False
    assert is_allowed([], item("red", "S")) is False      # 규칙이 없으면 전부 거절


def test_q4_order_does_not_matter_for_allow():
    is_allowed = load("q4_rules").is_allowed

    reversed_rules = [RULES[1], RULES[0]]

    assert is_allowed(reversed_rules, item("red", "L")) is True


# -- Q5. 번호 붙여 한 글자로 합치기 --

def test_q5_empty():
    format_problems = load("q5_report").format_problems

    assert format_problems([]) == "문제 없음"


def test_q5_one():
    format_problems = load("q5_report").format_problems

    assert format_problems(["ExecStart 없음"]) == "1. ExecStart 없음"


def test_q5_many():
    format_problems = load("q5_report").format_problems

    result = format_problems(
        [
            "ExecStart 없음",
            "WorkingDirectory 없음",
            "WantedBy 없음",
        ]
    )

    assert result == "1. ExecStart 없음\n2. WorkingDirectory 없음\n3. WantedBy 없음"


def test_q5_no_trailing_newline():
    format_problems = load("q5_report").format_problems

    result = format_problems(["a", "b"])

    assert not result.endswith("\n"), "마지막 줄 뒤에 줄바꿈이 붙으면 안 됨 (join을 써 볼 것)"
