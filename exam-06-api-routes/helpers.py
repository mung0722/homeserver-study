"""
helpers.py - 이미 완성된 도우미 (수정 금지, 읽기만!)

lms-api의 errors.py, runs_db.py(RunStore), job.py(execute_and_record)를 흉내 낸다.
"""


class PizzaError(Exception):
    """우리가 '예상한' 피자 굽기 실패의 부모 (LmsError 역할)"""


class OvenError(PizzaError):
    """오븐이 고장남 (LoginError 역할)"""


class DoughError(PizzaError):
    """반죽이 떨어짐 (ScrapeError 역할)"""


def real_bake() -> str:
    """
    진짜 오븐을 켠다고 치는 함수.

    테스트에서 이 함수가 '진짜로' 불리면 안 된다!
    → 불리면 바로 에러를 내서 알려 준다. 테스트는 create_app(..., bake=가짜)로 바꿔 끼운다.
    """
    raise RuntimeError("진짜 오븐을 켜려 함! (테스트에서는 bake를 바꿔 끼워야 함)")


class OrderStore:
    """
    주문 기록 저장소 (RunStore 역할). DB 대신 리스트에 보관한다.

    주문 하나 = dict
        {
            "id": 1,
            "status": "baking" / "done" / "failed",
            "summary": "페퍼로니 완성" 또는 None,
            "error_type": "OvenError" 또는 None,
            "error_message": "오븐 과열" 또는 None,
        }
    """

    def __init__(self):
        self.orders = []

    def start(self) -> int:
        """새 주문을 'baking'으로 만들고 번호를 돌려준다. (1, 2, 3, ...)"""
        order_id = len(self.orders) + 1

        self.orders.append(
            {
                "id": order_id,
                "status": "baking",
                "summary": None,
                "error_type": None,
                "error_message": None,
            }
        )

        return order_id

    def get(self, order_id: int) -> dict | None:
        """번호로 주문 하나 찾기. 없으면 None."""
        for order in self.orders:
            if order["id"] == order_id:
                return dict(order)

        return None

    def list(self, limit: int) -> list[dict]:
        """최신 주문부터 limit개 (ORDER BY id DESC LIMIT ? 역할)"""
        newest_first = list(reversed(self.orders))

        result = []
        for order in newest_first[:limit]:
            result.append(dict(order))

        return result

    def finish(self, order_id: int, summary: str) -> None:
        order = self.orders[order_id - 1]
        order["status"] = "done"
        order["summary"] = summary

    def fail(self, order_id: int, error_type: str, message: str | None) -> None:
        order = self.orders[order_id - 1]
        order["status"] = "failed"
        order["error_type"] = error_type
        order["error_message"] = message

    def last_finished(self) -> dict | None:
        """'baking'이 아닌 것 중 가장 최근 주문. 없으면 None."""
        for order in reversed(self.orders):
            if order["status"] != "baking":
                return dict(order)

        return None


def bake_and_record(store: OrderStore, order_id: int, bake) -> None:
    """
    bake()를 실행하고 결과를 store에 기록한다. (execute_and_record 역할, 완성본)

    bake : 인자 없이 불러서 summary 글자를 돌려주는 함수
    에러를 밖으로 던지지 않는다.
    """
    try:
        summary = bake()
    except PizzaError as error:
        store.fail(order_id, type(error).__name__, str(error))
        return
    except Exception as error:
        store.fail(order_id, type(error).__name__, None)
        return

    store.finish(order_id, summary)
