"""
B3. 방화벽 경비원 - ufw가 '들어오는 연결'을 판정하는 방법 흉내 내기

규칙은 문제지(README.md) B3 참고
"""
# TODO 1: 주소 범위를 다루는 표준 모듈 ipaddress 를 가져온다.
import ipaddress


# 엔백이의 실제 규칙 (완성본, 수정 금지)
#   ① Tailscale 문으로 들어오면 모두 허용
#   ② 집 LAN(192.168.219.0/24)에서 오는 22번(SSH)만 허용
# None = "아무거나"
SERVER_RULES = [
    {
        "interface": "tailscale0",
        "source": None,
        "port": None,
    },
    {
        "interface": None,
        "source": "192.168.219.0/24",
        "port": 22,
    },
]


def rule_matches(rule: dict, packet: dict) -> bool:
    # TODO 2: 규칙 하나가 연결(packet) 하나에 맞는지
    #   - rule의 interface 가 None이 아니고 packet의 interface 와 다르면 False
    #   - rule의 port 가 None이 아니고 packet의 port 와 다르면 False
    #   - rule의 source 가 None이 아니면:
    #       packet의 source(주소)가 rule의 source(범위) 안에 없으면 False
    #       (글자 비교 금지! ipaddress.ip_address / ip_network 와 in 을 쓸 것)
    #   - 셋 다 통과하면 True
    if rule["interface"] is not None and rule["interface"] != packet["interface"]:
        return False

    if rule["port"] is not None and rule["port"] != packet["port"]:
        return False
    if rule["source"] is not None:
        address = ipaddress.ip_address(packet["source"])
        network = ipaddress.ip_network(rule["source"])

        if address not in network:
            return False
    return True
    
    # pass  # 코드 작성 후 삭제


def is_allowed(rules: list[dict], packet: dict) -> bool:
    # TODO 3:
    #   - packet의 interface 가 "lo"(자기 자신)면 무조건 True
    #   - rules 중 하나라도 맞으면 True
    #   - 아무것도 안 맞으면 False (기본: deny incoming)
    if packet["interface"] == "lo":
        return True
    for rule in rules:
        if rule_matches(rule, packet):
            return True
    return False
    # pass  # 코드 작성 후 삭제


# TODO 4: 직접 쓰는 테스트 데이터 - SERVER_RULES 기준으로 '들어올 수 있나?'
#   한 줄 = (interface, source, port, 정답)
#     interface : "wlan0"(집 Wi-Fi 문) / "tailscale0" / "lo"
#     source    : 보낸 쪽 주소 글자 (예: "192.168.219.20")
#     port      : 숫자 (예: 22, 8001)
#     정답      : True / False
#   꼭 들어가야 하는 것 (README B3 참고):
#     - 집 LAN에서 22번 / 집 LAN에서 22번이 아닌 포트 / 집 밖 주소에서 Wi-Fi 문으로
#     - Tailscale 문으로 / 자기 자신(lo)
#   6줄 이상, 한 줄에 튜플 하나씩!
MY_CASES = [
    ("wlan0", "192.168.219.20", 22 , True),
    ("wlan0", "192.168.219.20", 20, False),
    ("wlan0", "203.0.113.7", 19, False),
    ("tailscale0", "100.22.132.20", 22, True),
    ("lo", "127.0.0.1", 8001, True),
    ("wlan0", "8.8.8.8", 1, False),
    ("wlan0", "192.168.219.20", 8001, False)
]
