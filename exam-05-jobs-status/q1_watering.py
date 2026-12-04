"""
B1. 물주기 1회 실행 - lms-api/app/job.py의 SyncResult, run_sync 응용

규칙은 문제지(README.md) B1 참고
"""
from dataclasses import dataclass

# TODO 1: helpers에서 SensorError와 send_report를 '이름으로' 가져온다.
#         (테스트가 q1_watering.send_report를 바꿔 끼운다!)
from helpers import SensorError, send_report

# TODO 2: 값이 안 바뀌는 dataclass WaterResult
#         필드 (이 순서로): checked, watered, unreadable (int), summary (str)
@dataclass(frozen=True)
class WaterResult:
    checked: int
    watered: int
    unreadable: int
    summary: str
    # pass  # 코드 작성 후 삭제

def run_watering(plants_fn, pump_factory) -> WaterResult:
    # TODO 3: plants_fn()을 불러 (식물 리스트, 고장 수)를 받는다. (튜플 언패킹)
    #         checked = 식물 수, watered = 0 으로 시작
    plants_list, broken = plants_fn()
    checked = len(plants_list)
    watered = 0

    # TODO 4: 식물 0개 + 고장 0개 → summary = "물 줄 식물 없음" (펌프 만들지 않기)
    #         그 밖에는:
    #           - 식물이 1개 이상이면 pump_factory()로 펌프를 '한 번' 만들고
    #             식물마다 pump.water(이름)이 True면 watered += 1
    #           - summary = f"식물 {checked}개 중 {watered}개 물 줌"
    if checked == 0 and broken == 0:
        summary = "물 줄 식물 없음"
    else:
        if checked >= 1:
            pump = pump_factory()
            for name in plants_list:
                if pump.water(name):
                    watered += 1
        summary = f"식물 {checked}개 중 {watered}개 물 줌"
        
    # TODO 5: send_report(summary)
    send_report(summary)

    # TODO 6: 고장이 1개 이상이면 SensorError(f"센서 {고장 수}개를 읽지 못함")을 던진다.
    if broken > 0:
        raise SensorError(f"센서 {broken}개를 읽지 못함")

    # TODO 7: WaterResult를 돌려준다. (필드 이름=값, 한 줄에 하나씩)
    return WaterResult(
        checked=checked,
        watered=watered,
        unreadable=broken,
        summary=summary
    )
    # pass  # 코드 작성 후 삭제
