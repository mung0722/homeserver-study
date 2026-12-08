"""
Q4. 도우미 함수 + 하나라도 맞으면 True (기초 3 ④) - 시험 07 B3의 연습판

옷 가게 입장 규칙. 규칙 하나 = {"color": "red" 또는 None, "size": "S" 또는 None}
    None = "아무거나"
옷 하나 = {"color": "blue", "size": "L"}
"""


def matches(rule: dict, item: dict) -> bool:
    # TODO 1: 규칙 하나가 옷 하나에 맞는지
    #   - rule의 color가 None이 아니고 item의 color와 다르면 → False
    #   - rule의 size가 None이 아니고 item의 size와 다르면 → False
    #   - 둘 다 통과 → True
    if rule["color"] is not None and rule["color"] != item["color"]:
        return False
    if rule["size"] is not None and rule["size"] != item["size"]:
        return False

    return True

    # pass  # 코드 작성 후 삭제


def is_allowed(rules: list[dict], item: dict) -> bool:
    # TODO 2: rules를 하나씩 돌며 matches(규칙, 옷)이 True면 바로 True
    #         끝까지 하나도 안 맞으면 False
    #         (함정: for 안에서 'else: return False' 를 쓰면 첫 규칙만 보고 끝나 버린다!)
    for i in rules:
        if matches(i, item):
            return True

    return False

    # pass  # 코드 작성 후 삭제
