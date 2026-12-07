"""
기초 연습 01 자동 채점기 - 수정 금지!

이번 채점기는 문제 파일을 '테스트 안에서' 하나씩 불러온다.
→ q3에 문법 에러가 있어도 q1, q2, q4, q5는 따로 채점된다. (시험 06의 교훈)

새로 나오는 문법:
    importlib.import_module("q1_filter")
        -> import q1_filter 와 같지만, 테스트 함수 안에서 부를 수 있다
"""
import importlib


def load(name):
    return importlib.import_module(name)


# -- Q1. 조건에 맞는 것만 모으기 --

def test_q1_basic():
    only_long = load("q1_filter").only_long

    assert only_long(["a", "abc", "abcd", "xy"], 2) == ["abc", "abcd"]


def test_q1_keeps_order_and_duplicates():
    only_long = load("q1_filter").only_long

    assert only_long(["banana", "kiwi", "banana"], 4) == ["banana", "banana"]


def test_q1_exactly_n_is_not_long():
    only_long = load("q1_filter").only_long

    assert only_long(["abc"], 3) == []          # 3글자는 3보다 '길지' 않다


def test_q1_empty_and_input_untouched():
    only_long = load("q1_filter").only_long

    assert only_long([], 1) == []

    words = ["long", "x"]
    only_long(words, 1)
    assert words == ["long", "x"]               # 받은 list를 망가뜨리면 안 됨


# -- Q2. 세어서 dict에 담기 --

def test_q2_basic():
    count_words = load("q2_count").count_words

    assert count_words(["사과", "배", "사과", "사과"]) == {
        "사과": 3,
        "배": 1,
    }


def test_q2_empty():
    count_words = load("q2_count").count_words

    assert count_words([]) == {}


def test_q2_order_is_first_seen():
    count_words = load("q2_count").count_words

    result = count_words(["b", "a", "b"])

    assert list(result) == ["b", "a"]          # 처음 나온 순서대로 이름표가 생긴다


# -- Q3. key=value 한 줄 나누기 --

def test_q3_basic():
    split_setting = load("q3_setting").split_setting

    assert split_setting("User=mung0722") == ("User", "mung0722")


def test_q3_spaces_are_removed():
    split_setting = load("q3_setting").split_setting

    assert split_setting("   Port =  8001  ") == ("Port", "8001")


def test_q3_only_first_equal_sign():
    split_setting = load("q3_setting").split_setting

    assert split_setting("Environment=MODE=prod") == ("Environment", "MODE=prod")


def test_q3_skipped_lines_give_none():
    split_setting = load("q3_setting").split_setting

    assert split_setting("a=b") == ("a", "b")       # 정상 줄은 튜플 (pass만으로는 통과 못 하게)
    assert split_setting("") is None
    assert split_setting("     ") is None
    assert split_setting("# 주석=이지만 무시") is None
    assert split_setting("   # 들여쓴 주석") is None
    assert split_setting("app.main:build_app --factory") is None     # = 이 없음


def test_q3_inline_hash_stays():
    split_setting = load("q3_setting").split_setting

    assert split_setting("RestartSec=5   # 5초") == ("RestartSec", "5   # 5초")


# -- Q4. 반복하며 기억하기 (장보기 목록) --

def test_q4_basic():
    group = load("q4_group").group

    text = "[과일]\n사과\n배\n[채소]\n당근"

    assert group(text) == {
        "과일": ["사과", "배"],
        "채소": ["당근"],
    }


def test_q4_blank_lines_and_spaces():
    group = load("q4_group").group

    text = "\n  [과일]  \n\n   사과   \n\n"

    assert group(text) == {"과일": ["사과"]}


def test_q4_items_before_any_section_are_ignored():
    group = load("q4_group").group

    assert group("사과\n[과일]\n배") == {"과일": ["배"]}


def test_q4_empty_section_and_empty_text():
    group = load("q4_group").group

    assert group("[과일]\n[채소]\n당근") == {
        "과일": [],
        "채소": ["당근"],
    }
    assert group("") == {}


def test_q4_same_section_again_continues():
    group = load("q4_group").group

    text = "[과일]\n사과\n[채소]\n당근\n[과일]\n배"

    assert group(text) == {
        "과일": ["사과", "배"],          # 두 번째 [과일]이 '사과'를 지우면 안 됨
        "채소": ["당근"],
    }


# -- Q5. dict 검사해서 문제 목록 만들기 --

def test_q5_good_user():
    find_problems = load("q5_check").find_problems

    user = {
        "name": "민수",
        "age": 23,
        "email": "minsu@example.com",
    }

    assert find_problems(user) == []


def test_q5_email_is_optional():
    find_problems = load("q5_check").find_problems

    assert find_problems({"name": "민수", "age": 23}) == []


def test_q5_each_problem():
    find_problems = load("q5_check").find_problems

    assert find_problems({"age": 23}) == ["이름 없음"]
    assert find_problems({"name": "민수"}) == ["나이 없음"]
    assert find_problems({"name": "민수", "age": -1}) == ["나이가 음수"]
    assert find_problems({"name": "민수", "age": 0}) == []
    assert find_problems({"name": "민수", "age": 23, "email": "minsu.com"}) == ["이메일 형식 틀림"]


def test_q5_all_problems_in_order():
    find_problems = load("q5_check").find_problems

    assert find_problems({"email": "no-at-sign"}) == [
        "이름 없음",
        "나이 없음",
        "이메일 형식 틀림",
    ]


def test_q5_returns_a_list():
    find_problems = load("q5_check").find_problems

    result = find_problems({})

    assert isinstance(result, list), "None이 나왔다면 problems = problems.append(...) 를 의심!"
    assert result == ["이름 없음", "나이 없음"]
