"""
B1 + B2. 피자 주문 API - lms-api/app/main.py의 create_app 응용

규칙은 문제지(README.md) B1, B2 참고
"""
# TODO 1: 필요한 것 가져오기
#         - secrets, threading
#         - fastapi에서 BackgroundTasks, FastAPI, Header, HTTPException, Query
#         - helpers에서 bake_and_record, real_bake
from fastapi import FastAPI

from helpers import real_bake


def create_app(store, staff_key, bake=real_bake):
    app = FastAPI(title="Pizza API")

    # TODO 2 (B2): 오븐 자물쇠를 app.state.oven_lock 에 넣어 둔다.

    def last_order_info():
        # TODO 3 (B1): store.last_finished()로 마지막으로 끝난 주문을 꺼낸다.
        #   - 없으면 None
        #   - "failed"면 summary = "[에러종류] 메시지"  (메시지가 None이면 "[에러종류]"만)
        #   - 그 밖에는 summary = 주문의 summary
        #   - {"id": ..., "status": ..., "summary": ...} 를 돌려준다.
        pass  # 코드 작성 후 삭제

    @app.get("/health")
    def health():
        # TODO 4 (B1): 마지막으로 끝난 주문이 없거나 "failed"면 "degraded", 아니면 "ok"
        #   돌려줄 것: {"service": "pizza", "status": ..., "last_order": last_order_info()}
        pass  # 코드 작성 후 삭제

    # TODO 5 (B1): limit의 기본값 자리를 Query(...)로 바꾼다. (기본 10, 1 이상, 50 이하)
    @app.get("/orders")
    def list_orders(limit: int = 10):
        # store.list(limit)를 돌려준다.
        pass  # 코드 작성 후 삭제

    @app.get("/orders/{order_id}")
    def get_order(order_id: int):
        # TODO 6 (B1): store.get(order_id). 없으면 404 (detail에 설명 글자)
        pass  # 코드 작성 후 삭제

    # TODO 7 (B2): 성공하면 202가 나가도록 데코레이터를 고친다.
    @app.post("/orders")
    def order(
        # TODO 8 (B2): 매개변수 두 개
        #   - background_tasks (BackgroundTasks)
        #   - x_staff_key: 헤더 X-Staff-Key 에서 받는다. 없으면 None
    ):
        # TODO 9 (B2): 문지기
        #   - 키가 없으면 401
        #   - compare_digest로 비교해서 틀리면 401  (.encode() 잊지 말 것)

        # TODO 10 (B2): 자물쇠
        #   - 요청마다 app.state.oven_lock 에서 꺼내 쓴다.
        #   - 기다리지 말고 바로 시도 → 실패하면 409

        # TODO 11 (B2): 주문 기록 시작
        #   - order_id = store.start()
        #   - 실패하면 자물쇠를 풀고, 원래 에러를 그대로 다시 던진다.

        # TODO 12 (B2): 백그라운드 예약
        #   - 안쪽 함수 bake_in_background():
        #         bake_and_record(store, order_id, bake) 를 부르고
        #         성공이든 실패든 반드시 자물쇠를 푼다.
        #   - background_tasks에 '예약'한다. (괄호 주의!)

        # TODO 13 (B2): {"order_id": ..., "status": "baking"} 을 돌려준다.
        pass  # 코드 작성 후 삭제

    return app
