"""
Q5. dict 검사해서 문제 목록 만들기 (기초 1: in, .get, append)

find_problems(user): user dict에서 문제를 찾아 '아래 순서대로' 메시지 list로 돌려준다.
    1. "name" 이름표가 없으면                  "이름 없음"
    2. "age"가 없으면                         "나이 없음"
       "age"가 있는데 0보다 작으면              "나이가 음수"
    3. "email"이 '있는데' "@"가 들어 있지 않으면  "이메일 형식 틀림"
       (email이 아예 없는 건 문제가 아님)
    문제가 없으면 []
"""


def find_problems(user: dict) -> list[str]:
    # TODO 1: 문제 목록(빈 list)을 만든다.
    problems = []

    # TODO 2: 이름 검사 (힌트: "name" not in user)
    if "name" not in user:
        problems.append("이름 없음")

    # TODO 3: 나이 검사
    #         user["age"] 로 꺼내면 없을 때 KeyError! → .get 으로 꺼낸다.
    #         None이면 "나이 없음", 아니고 0보다 작으면 "나이가 음수"  (if / elif)
    age = user.get("age")
    if age == None:
        problems.append("나이 없음")
    elif age < 0:
        problems.append("나이가 음수")
        

    # TODO 4: 이메일 검사 (.get 으로 꺼내서, None이 아니고 "@"가 없을 때만)
    email = user.get("email")
    if email != None and "@" not in email:
        problems.append("이메일 형식 틀림")

    # TODO 5: 문제 목록을 돌려준다.
    return problems
   #  pass  # 코드 작성 후 삭제
