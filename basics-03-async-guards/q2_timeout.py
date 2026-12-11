"""
Q2. 시간 제한 (기초 03 ③)

ask(seconds_needed, limit):
    대답에 seconds_needed 초가 걸리는 서버에게 묻는다. limit 초 안에 끝나면 return "ok"
    limit 초가 지나면 기다리지 않고 return "시간 초과"
        ask(0.1, limit=0.5)  →  "ok"
        ask(5,   limit=0.2)  →  "시간 초과"   (5초를 다 기다리면 안 됨!)

ask_many(needs, limit):
    needs 의 서버들에게 '한꺼번에' 묻고, 결과를 needs 순서대로 리스트로
        ask_many([0.1, 5, 5], limit=0.3)  →  ["ok", "시간 초과", "시간 초과"]   (약 0.3초)
"""
import asyncio


async def ask(seconds_needed: float, limit: float) -> str:
    # TODO 1: try: 안에서
    #             async with asyncio.timeout(limit):
    #                 asyncio.sleep(seconds_needed) 를 await 한다
    #         except TimeoutError: 이면 return "시간 초과"
    try:
        async with asyncio.timeout(limit):
            await asyncio.sleep(seconds_needed)
    except TimeoutError:
        return "시간 초과"

    # TODO 2: try 를 무사히 지나왔으면 return "ok"
    return "ok"

    # pass  # 코드 작성 후 삭제


async def ask_many(needs: list[float], limit: float) -> list[str]:
    # TODO 3: Q1 all_at_once 와 같은 모양
    #         주문서 리스트 → for 로 ask(seconds_needed, limit) 를 append (await 없이)
    #         → asyncio.gather(*jobs) 를 await → list(...) 로 return
    jobs = []
    for seconds_needed in needs:
        jobs.append(ask(seconds_needed, limit))

    result = await asyncio.gather(*jobs)
    return list(result)
    # pass  # 코드 작성 후 삭제
