"""
B3. 상태 판정과 경계값 테스트 쓰기 - lms-api/app/health.py 응용

규칙은 문제지(README.md) B3 참고
"""
from datetime import datetime, timedelta

# 24시간 이상 물을 안 줬으면 문제
DRY_AFTER = timedelta(hours=24)


def compute_status(
    last_run: dict | None,
    last_watered_at: datetime | None,
    now: datetime,
) -> str:
    # TODO 1: last_run이 있고 status가 "failed"면 "degraded"
    #         (None일 때 last_run["status"]를 읽으면 안 된다! 순서 주의)
    if last_run is not None and last_run["status"] == "failed":
        return "degraded"
    
    # TODO 2: last_watered_at이 None이면 "degraded"
    if last_watered_at is None:
        return "degraded"

    # TODO 3: now - last_watered_at 이 DRY_AFTER '이상'이면 "degraded"
    if now - last_watered_at >= DRY_AFTER:
        return "degraded"

    # TODO 4: 그 밖에는 "ok"
    return "ok"
    # pass  # 코드 작성 후 삭제


# TODO 5: 직접 쓰는 테스트 데이터
#   한 줄 = (last_run, 몇_시간_전, 정답)
#     last_run   : {"status": "success"} / {"status": "failed"} / None
#     몇_시간_전 : 숫자 (예: 23.5) 또는 None (물 준 기록 없음)
#     정답       : "ok" 또는 "degraded"
#   꼭 들어가야 하는 것:
#     - 24시간 딱 / 24보다 조금 적은 값 / 24보다 조금 많은 값
#     - last_run이 failed인 줄, last_run이 None인 줄
#   한 줄에 튜플 하나씩!
MY_CASES = [
    ({"status": "success"}, 24, "degraded"),
    ({"status": "failed"}, 1, "degraded"),
    ({"status": "success"}, 10, "ok"),
    ({"status": "success"}, 23.9, "ok"),
    ({"status": "success"}, 24.1, "degraded"),
    (None, None, "degraded")
]
