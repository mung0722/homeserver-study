"""
Q4. 반복하며 기억하기 (기초 2: current 변수, continue, [1:-1])

group(text):
    "[과일]\n사과\n배\n[채소]\n당근"  →  {"과일": ["사과", "배"], "채소": ["당근"]}

기초 2 설명의 group 함수에서 두 가지가 다르다:
    - 칸 이름보다 먼저 나온 물건은 무시한다. (KeyError: None 막기)
    - 같은 칸이 또 나오면 '이어서' 넣는다. (이미 있는 칸을 빈 list로 덮어쓰지 않기)
"""


def group(text: str) -> dict[str, list[str]]:
    # TODO 1: 결과 dict, '지금 칸' 기억 변수(처음엔 None)를 만든다.
    result = {}
    now = None

    # TODO 2: text.splitlines()로 한 줄씩 돌면서
    #   - 앞뒤 공백을 지운다.
    #   - 빈 줄이면 continue
    #   - "[" 로 시작하고 "]" 로 끝나면:
    #         지금 칸 = 괄호를 뗀 이름
    #         그 칸이 결과에 '아직 없을 때만' 빈 list를 만든다
    #         continue
    #   - 지금 칸이 None이면 continue
    #   - 그 밖에는 지금 칸의 list에 append
    for i in text.splitlines():
        i = i.strip()
        if i == "":
            continue

        if i.startswith("[") and i.endswith("]"):
            now = i[1:-1]
            if now not in result:
                result[now] = []
            continue

        if now == None:
            continue

        result[now].append(i)

    # TODO 3: 결과를 돌려준다.
    return result
    # pass  # 코드 작성 후 삭제
