"""
Q3. 대답 판정하기 - 위에서부터 거르기 (기초 03 ④)

judge(reply): 서버의 대답 하나를 보고 {"status": ..., "detail": ...} 를 돌려준다.

reply 의 모양
    None                                   → 연결 자체가 안 됨 (서버 꺼짐)
    {"code": 200, "body": {...}}           → 200 + JSON dict
    {"code": 404, "body": {...}}           → 200이 아님
    {"code": 200, "body": "<html>..."}     → body 가 dict 가 아님 (글자, 리스트 등)

아래 순서대로 거르고, 걸리면 '바로' return 한다.
    1. reply 가 None                        → {"status": "down", "detail": "연결 실패"}
    2. reply["code"] 가 200 이 아님          → {"status": "down", "detail": f"HTTP {코드}"}
    3. reply["body"] 가 dict 가 아님         → {"status": "down", "detail": "JSON 아님"}
    4. body 의 "status" 가 정확히 "ok"도 "degraded"도 아님
                                            → {"status": "down", "detail": "알 수 없는 상태"}
    5. 여기까지 왔으면                       → {"status": body의 status, "detail": body 의 "last_job"}
                                               (last_job 이 없으면 None)

기억할 것: ok / degraded 는 '서버가 스스로 말한 것', down 은 '판정하는 쪽이 붙이는 것'
"""


def down(detail: str) -> dict:
    # 완성된 도우미 함수 (수정 금지): down 결과를 만든다
    return {
        "status": "down",
        "detail": detail,
    }


def judge(reply: dict | None) -> dict:
    # TODO 1: reply 가 None 이면 return down("연결 실패")
    if reply is None:
        return down("연결 실패")

    # TODO 2: reply["code"] 가 200 이 아니면 return down(f"HTTP {reply['code']}")
    if reply["code"] != 200:
        return down(f"HTTP {reply['code']}")

    # TODO 3: body = reply["body"]
    #         body 가 dict 가 아니면 return down("JSON 아님")
    #         (힌트: isinstance(body, dict) 는 body 가 dict 일 때 True)
    body = reply["body"]
    if not isinstance(body, dict):
        return down("JSON 아님")

    # TODO 4: status = body.get("status")
    #         status 가 "ok" 도 아니고 "degraded" 도 아니면 return down("알 수 없는 상태")
    status = body.get("status")
    if status != "ok" and status != "degraded":
        return down("알 수 없는 상태")

    # TODO 5: return {"status": status, "detail": body.get("last_job")}
    return {"status": status, "detail": body.get("last_job")}
    # pass  # 코드 작성 후 삭제
