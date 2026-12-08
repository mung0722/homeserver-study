"""
Q5. 번호 붙여 한 글자로 합치기 (기초 3 ⑤)

format_problems(["ExecStart 없음", "WantedBy 없음"])
    →  "1. ExecStart 없음\n2. WantedBy 없음"
format_problems([])  →  "문제 없음"
"""


def format_problems(problems: list[str]) -> str:
    # TODO 1: 비어 있으면 "문제 없음"
    if len(problems) == 0:
        return "문제 없음"

    # TODO 2: enumerate(problems, start=1) 로 (번호, 문제)를 받아
    #         f"{번호}. {문제}" 를 빈 list에 append
    problems_list = []
    for num, pro in enumerate(problems, start=1):
        problems_list.append(f"{num}. {pro}")

    # TODO 3: "\n".join(그 list) 를 돌려준다.  (마지막 줄 뒤에는 줄바꿈이 붙지 않는다)
    return "\n".join(problems_list)
    # pass  # 코드 작성 후 삭제
