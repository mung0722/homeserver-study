"""
Q3. 네트워크 속도 (Task 12 퀴즈 Q5)

랜카드는 '켜진 뒤로 받은 총량(바이트)'만 알려 준다. 자동차의 누적 주행거리 같은 것.
속도 = (지금 총량 - 전에 본 총량) ÷ 걸린 초

sum_real(cards)
    cards: {"랜카드 이름": 받은 총량} 딕셔너리
    이름이 REAL_PREFIXES 중 하나로 시작하는 '진짜 랜카드'만 더한다.
    예) {"lo": 999, "tailscale0": 50, "enp1s0": 10, "wlp2s0": 20}  ->  30

speed(before, now, seconds)
    1초당 바이트. 예) speed(20000, 70000, 10) -> 5000.0
    seconds 가 0 이하면 0 (0 으로 나누면 안 된다)
    음수가 나오면 0 (랜카드를 뺐다 꽂으면 총량이 0 부터 다시 시작한다)

speeds_from_samples(samples)
    samples: (시각, 총량) 튜플의 리스트. 시각 순서대로 들어 있다.
        [(0, 1000), (5, 6000), (10, 6000)]
    바로 앞 샘플과 비교한 속도들의 리스트를 돌려준다. 첫 샘플은 비교할 짝이 없어서 건너뛴다.
        -> [1000.0, 0.0]
    샘플이 0개나 1개면 빈 리스트

format_speed(bytes_per_second)
    1024 로 나눠 KB/s, 1024 KB 이상이면 MB/s. 소수점 한 자리.
    5000      -> "4.9 KB/s"
    3145728   -> "3.0 MB/s"
"""
REAL_PREFIXES = ("en", "eth", "wl")


def sum_real(cards: dict[str, int]) -> int:
    # TODO 1: 합계를 0 으로 시작한다
    total = 0
    # TODO 2: cards.items() 로 이름과 총량을 꺼내서
    #         이름이 REAL_PREFIXES 로 시작하지 않으면 continue
    #         (startswith 에 튜플을 주면 '이 중 하나로 시작하면 True')
    for card, speed in cards.items():
        if not card.startswith(REAL_PREFIXES):
            continue

    # TODO 3: 진짜 랜카드면 합계에 더하고, 마지막에 return
        total += speed
    return total
    # pass  # 코드 작성 후 삭제


def speed(before: int, now: int, seconds: float) -> float:
    # TODO 4: seconds 가 0 이하면 0 을 return
    if seconds <= 0:
        return 0
    # TODO 5: (now - before) / seconds 를 계산하고
    #         max(0, 값) 으로 음수를 막아서 return
    cal = (now - before) / seconds
    return max(0, cal)
    # pass  # 코드 작성 후 삭제


def speeds_from_samples(samples: list[tuple[float, int]]) -> list[float]:
    # TODO 6: 결과를 담을 빈 리스트를 만든다
    result = []
    # TODO 7: '바로 전 샘플'을 기억할 변수를 None 으로 만든다
    #         (반복문 '밖'에 둘까, '안'에 둘까? 이게 이 문제의 핵심!)
    sample = None
    # TODO 8: samples 를 (시각, 총량) 으로 하나씩 꺼내서
    #         전 샘플이 None 이 아니면 speed(...) 를 계산해서 결과에 append
    #         그리고 지금 샘플을 '전 샘플'로 기억해 둔다
    for time, total in samples:
        if sample is not None:
            result.append(speed(sample[1], total, time - sample[0]))
        sample = (time, total)
    # TODO 9: 결과를 return
    return result
    # pass  # 코드 작성 후 삭제


def format_speed(bytes_per_second: float) -> str:
    # TODO 10: kb = bytes_per_second / 1024
    kb = bytes_per_second / 1024
    # TODO 11: kb 가 1024 보다 작으면 f"{kb:.1f} KB/s" 를 return
    if kb < 1024:
        return f"{kb:.1f} KB/s"
    # TODO 12: 아니면 mb 로 한 번 더 나눠서 f"{mb:.1f} MB/s" 를 return
    else:
        mb = kb / 1024
        return f"{mb:.1f} MB/s"
    # pass  # 코드 작성 후 삭제
