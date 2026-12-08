"""
Q2. .items()로 돌며 '지금까지 최고'를 기억하기 (기초 3 ②)

best_student(scores): 점수가 가장 높은 학생 이름. 같은 점수면 먼저 나온 학생. 비어 있으면 None
    best_student({"민수": 80, "지수": 95})  →  "지수"
"""


def best_student(scores: dict[str, int]) -> str | None:
    # TODO 1: '지금까지 최고' 이름과 점수를 기억할 변수 두 개 (처음엔 둘 다 None)
    #         (점수를 0으로 시작하면? 모두 음수일 때 틀린다! 채점기가 확인함)
    best_name = None
    best_grade = None

    # TODO 2: scores.items()로 (이름, 점수)를 하나씩 받으면서
    #         아직 기억한 게 없거나(None), 지금 점수가 기억한 점수보다 '크면' → 둘 다 바꿔 기억
    #         (같을 때 바꾸면 '먼저 나온 학생' 규칙이 깨진다)
    for name, grade in scores.items():
        if best_grade is None:
            best_name = name
            best_grade = grade

        if grade > best_grade:
            best_name = name
            best_grade = grade

    # TODO 3: 기억한 이름을 돌려준다.
    return best_name
    # pass  # 코드 작성 후 삭제
