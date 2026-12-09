"""
B2. 유닛 파일 검사기 - 오늘 겪은 실수를 미리 잡아 주는 도구

규칙은 문제지(README.md) B2 참고
units 는 B1의 parse_unit 결과와 같은 모양의 dict (B1을 몰라도 풀 수 있다)
"""


def check_service(units: dict) -> list[str]:
    # TODO 1: "Service" 칸이 없으면 바로 ["[Service] 칸 없음"] 을 돌려준다.
    if "Service" not in units:
        return ["[Service] 칸 없음"]

    service = units["Service"]
    
    # TODO 2: 문제 목록(빈 리스트)을 만든다.
    problems = []

    # TODO 3: ExecStart
    #   - 없으면 "ExecStart 없음"
    #   - '/' 로 시작하지 않으면 "ExecStart는 절대 경로여야 함"
    command = service.get("ExecStart")

    if command is None:
        problems.append("ExecStart 없음")
    elif not command.startswith("/"):
        problems.append("ExecStart는 절대 경로여야 함")


    # TODO 4: 모든 칸의 모든 값을 돌면서 '#' 이 들어 있으면 f"줄 중간 주석: {key}"
    for section in units.values(): # section = 칸 하나의 dict
        for key, value in section.items():
            if '#' in value:
                problems.append(f"줄 중간 주석: {key}")


    # TODO 5: Type 이 "oneshot" 이 아니면 (= 계속 떠 있는 서버라면) 아래 순서대로
    #   - WorkingDirectory 가 없으면 "WorkingDirectory 없음"
    #   - Restart 가 정확히 "on-failure" 가 아니면 "Restart=on-failure 없음"
    #   - Install 칸의 WantedBy 가 없으면 "WantedBy 없음"   (Install 칸 자체가 없어도 마찬가지)
    if service.get("Type") != "oneshot":
        if service.get("WorkingDirectory") is None:
            problems.append("WorkingDirectory 없음")

        if service.get("Restart") != "on-failure":
            problems.append("Restart=on-failure 없음")

        install = units.get("Install", {})
        if install.get("WantedBy") is None:
            problems.append("WantedBy 없음")

    # TODO 6: 문제 목록을 돌려준다.
    return problems
    # pass  # 코드 작성 후 삭제
