"""
Q1. 조건에 맞는 것만 모으기 (기초 1: list, append)

only_long(words, n): words 중에서 글자 수가 n보다 '긴' 것만 순서대로 모은 새 list
    only_long(["a", "abc", "abcd"], 2)  →  ["abc", "abcd"]
"""


def only_long(words: list[str], n: int) -> list[str]:
    # TODO 1: 결과를 담을 빈 list를 만든다.
    result = []
    # TODO 2: words를 for로 하나씩 꺼낸다.
    #         글자 수(len)가 n보다 크면 결과 list에 append 한다.
    #         (주의: append는 None을 돌려준다. 결과를 다시 받지 말 것!)
    for i in words:
        if len(i) > n:
            result.append(i)

    # TODO 3: 결과 list를 돌려준다.
    return result
    # pass  # 코드 작성 후 삭제
