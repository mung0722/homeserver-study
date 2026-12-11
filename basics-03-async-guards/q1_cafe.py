"""
Q1. 카페 직원 (기초 03 ①②)

make_tea(name, seconds): seconds 초 기다렸다가 "<name> 완료" 를 돌려준다
one_by_one(orders):  주문을 '하나씩 차례로' 만든다  → 0.2초짜리 3개면 약 0.6초
all_at_once(orders): 주문을 '한꺼번에' 만든다       → 0.2초짜리 3개면 약 0.2초

orders 는 (이름, 걸리는 초) 튜플의 리스트
    [("아메리카노", 0.2), ("라떼", 0.1)]
결과는 둘 다 '주문 순서 그대로'
    ["아메리카노 완료", "라떼 완료"]
"""
import asyncio


async def make_tea(name: str, seconds: float) -> str:
    # TODO 1: asyncio.sleep 으로 seconds 초 '기다린다' (await 꼭!)
    await asyncio.sleep(seconds)
    # TODO 2: return f"{name} 완료"
    return f"{name} 완료"
    # pass  # 코드 작성 후 삭제


async def one_by_one(orders: list[tuple[str, float]]) -> list[str]:
    # TODO 3: 결과를 담을 빈 리스트를 만든다.
    result = []

    # TODO 4: orders 를 (name, seconds) 로 하나씩 꺼내서
    #         make_tea 를 'for 안에서 await' 하고, 결과를 append 한다.
    for name, seconds in orders:
        tea = await make_tea(name, seconds)
        result.append(tea)

    # TODO 5: 결과 리스트를 return 한다.
    return result
    # pass  # 코드 작성 후 삭제


async def all_at_once(orders: list[tuple[str, float]]) -> list[str]:
    # TODO 6: 주문서(작업)를 담을 빈 리스트 jobs 를 만든다.
    jobs = []
    # TODO 7: orders 를 하나씩 꺼내서 make_tea(name, seconds) 를 jobs 에 append 한다.
    #         (여기서는 await 를 붙이지 않는다! 주문서만 모은다)
    for name, seconds in orders:
        jobs.append(make_tea(name, seconds))
    # TODO 8: asyncio.gather(*jobs) 를 await 해서 결과를 받고,
    #         list(...) 로 바꿔서 return 한다.
    result = await asyncio.gather(*jobs)

    return list(result)
    # pass  # 코드 작성 후 삭제
