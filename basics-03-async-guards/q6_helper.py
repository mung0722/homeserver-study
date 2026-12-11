"""
Q6. 아르바이트생에게 맡기기 - create_task (기초 03 ⑦)

count_forever(ticks, interval): (완성본, 수정 금지)
    영원히 반복: ticks 에 1 을 append → interval 초 쉬기
    끝나지 않는 함수! 그대로 await 하면 영원히 기다린다.

work_while_counting(work_seconds, interval):
    count_forever 를 '뒤에서 따로' 돌려 두고, 나는 work_seconds 초 동안 일한다.
    일이 끝나면 아르바이트생을 멈추고, 그동안 몇 번 셌는지 return 한다.
        work_while_counting(0.35, interval=0.1)  →  4 근처 (0, 0.1, 0.2, 0.3초에 한 번씩)
"""
import asyncio


async def count_forever(ticks: list, interval: float) -> None:
    # 완성본 (수정 금지)
    while True:
        ticks.append(1)
        await asyncio.sleep(interval)


async def work_while_counting(work_seconds: float, interval: float) -> int:
    # TODO 1: 빈 리스트 ticks 를 만든다.
    ticks = []

    # TODO 2: helper = asyncio.create_task(count_forever(ticks, interval))
    #         (await count_forever(...) 로 쓰면 영원히 안 끝난다!)
    helper = asyncio.create_task(count_forever(ticks, interval))

    # TODO 3: 나는 asyncio.sleep 으로 work_seconds 초 동안 '일한다' (await)
    await asyncio.sleep(work_seconds)

    # TODO 4: helper.cancel() 로 아르바이트생을 멈춘다.
    helper.cancel()

    # TODO 5: len(ticks) 를 return 한다.
    return len(ticks)
    # pass  # 코드 작성 후 삭제
