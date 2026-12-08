"""
Q3. key=value 한 줄 나누기 (기초 2: strip, startswith, split("=", 1))

split_setting(line):
    "  Port = 8001 "        →  ("Port", "8001")
    "Environment=MODE=prod" →  ("Environment", "MODE=prod")
    빈 줄 / # 주석 / = 없는 줄  →  None
"""


def split_setting(line: str) -> tuple[str, str] | None:
    # TODO 1: 앞뒤 공백을 지운 새 글자를 line에 다시 받는다.
    text = line.strip()

    # TODO 2: 보호 장치 세 개 (하나라도 걸리면 return None)
    #   - 빈 글자
    #   - "#" 으로 시작
    #   - "=" 이 들어 있지 않음   (이게 없으면 아래 줄에서 ValueError!)
    if text == "":
        return None

    if text.startswith("#"):
        return None

    if "=" not in text:
        return None


    # TODO 3: 첫 번째 "=" 에서 한 번만 잘라 key, value 두 변수로 받는다.
    key, value = text.split("=", 1)

    # TODO 4: 둘 다 앞뒤 공백을 지워서 (key, value) 튜플로 돌려준다.
    key = key.strip()
    value = value.strip()

    return (key, value)

    # pass  # 코드 작성 후 삭제
