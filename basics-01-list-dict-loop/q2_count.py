"""
Q2. 세어서 dict에 담기 (기초 1: dict 넣기, in)

count_words(words): 각 단어가 몇 번 나왔는지 센 dict
    count_words(["사과", "배", "사과"])  →  {"사과": 2, "배": 1}
"""


def count_words(words: list[str]) -> dict[str, int]:
    # TODO 1: 결과를 담을 빈 dict를 만든다.
    result = {}

    # TODO 2: words를 for로 하나씩 꺼낸다.
    #   - 그 단어가 이미 dict의 이름표로 있으면 → 값에 1을 더해서 다시 넣는다.
    #   - 없으면 → 그 이름표로 1을 넣는다.
    for i in words:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    # TODO 3: dict를 돌려준다.
    return result
    # pass  # 코드 작성 후 삭제
