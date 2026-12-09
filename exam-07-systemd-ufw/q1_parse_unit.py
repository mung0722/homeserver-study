"""
B1. 유닛 파일 읽기 - systemd가 .service 파일을 '어떻게 읽는지' 흉내 내기

규칙은 문제지(README.md) B1 참고
"""


def parse_unit(text: str) -> dict:
    # TODO 1: 결과를 담을 빈 dict, 지금 칸 이름(처음엔 None)을 준비한다.
    result = {}
    current = None

    # TODO 2: text를 한 줄씩 돌면서 (힌트: text.splitlines())
    #   - 앞뒤 공백을 지운다.
    #   - 빈 줄 → 건너뛴다.
    #   - '#' 또는 ';' 로 시작 → 주석, 건너뛴다.
    #   - '[이름]' → 지금 칸을 바꾼다. 처음 보는 칸이면 빈 dict를 만든다. (이미 있으면 그대로 이어 쓴다)
    #   - 아직 칸이 없으면 → 건너뛴다.
    #   - '=' 이 없으면 → 건너뛴다.
    #   - 그 밖에는 '첫 번째 =' 에서 나눠서 key, value (둘 다 앞뒤 공백 제거) 를 지금 칸에 넣는다.
    #     (줄 중간의 '#' 은 지우지 않는다! systemd처럼 값의 일부로 남긴다)
    for line in text.splitlines():
        line = line.strip()
        if line == "":
            continue
        if line.startswith("#") or line.startswith(";"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = line[1:-1]
            if current not in result:
                result[current] = {}
        if current is None:
            continue
        if '=' not in line:
            continue

        key, value = line.split('=', 1)
        key = key.strip()
        value = value.strip()

        result[current][key] = value

    # TODO 3: 결과를 돌려준다.
    return result
    # pass  # 코드 작성 후 삭제


def exec_args(units: dict) -> list[str]:
    # TODO 4: units의 "Service" 칸에서 "ExecStart" 값을 꺼낸다.
    #   - 칸이 없거나 ExecStart가 없으면 빈 리스트
    #   - 있으면 공백으로 나눈 리스트 (힌트: .split())
    service = units.get("Service", {})

    command = service.get("ExecStart")

    if command is None:
        return []

    return command.split(" ")
    

    # pass  # 코드 작성 후 삭제
