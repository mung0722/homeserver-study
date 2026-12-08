"""
Q3. 상자 안의 상자에서 안전하게 꺼내기 (기초 3 ③)

get_setting(units, "Service", "User")
    → units에 "Service" 칸이 있고 그 안에 "User"가 있으면 그 값
    → 칸이 없거나, 칸은 있는데 키가 없으면 None   (어떤 경우에도 KeyError 금지!)
has_setting(...): get_setting 결과가 None이 아니면 True
"""


def get_setting(units: dict, section: str, key: str) -> str | None:
    # TODO 1: units에서 section 칸을 꺼낸다. 없으면 빈 dict {} 를 대신 쓴다. (.get의 기본값)
    unit = units.get(section, {})

    # TODO 2: 그 칸에서 key를 .get으로 꺼내 돌려준다.
    return unit.get(key)
    # pass  # 코드 작성 후 삭제


def has_setting(units: dict, section: str, key: str) -> bool:
    # TODO 3: get_setting을 재사용한다.
    if get_setting(units, section, key) is not None:
        return True

    return False

    # pass  # 코드 작성 후 삭제
