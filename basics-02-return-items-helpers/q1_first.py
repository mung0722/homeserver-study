"""
Q1. 찾으면 바로 return (기초 3 ①)

first_negative(nums): 처음 만난 음수. 없으면 None
    first_negative([3, -1, -5])  →  -1
has_negative(nums): 음수가 하나라도 있으면 True
"""


def first_negative(nums: list[int]) -> int | None:
    # TODO 1: nums를 하나씩 돌다가 0보다 작은 걸 만나면 '바로' 그 값을 return
    #         (찾았는데 계속 돌면 채점기가 잡아낸다!)
    for i in nums:
        if i < 0:
            return i

    # TODO 2: for가 끝까지 돌았다 = 못 찾았다 → None
    return None
    # pass  # 코드 작성 후 삭제


def has_negative(nums: list[int]) -> bool:
    # TODO 3: 위의 first_negative를 '불러서' 결과가 None이 아니면 True
    #         (같은 for를 또 쓰지 말고 이미 만든 함수를 재사용!)
    #         주의: 찾은 음수가 무엇이든 True/False 로 돌려줘야 한다.
    if first_negative(nums) is not None:
        return True
    return False
    # pass  # 코드 작성 후 삭제
