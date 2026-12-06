"""
B3. 요청 시나리오 직접 쓰기 - 상태 코드 연습

규칙은 문제지(README.md) B3 참고

한 줄 = (method, path, key, 정답_상태코드)
    method : "GET" 또는 "POST"
    path   : "/health", "/orders/1", "/orders?limit=5" ...
    key    : None (헤더 없음) / "good" (올바른 키) / "wrong" (틀린 키)
    정답   : 200, 202, 401, 404, 409, 422 중 하나 (숫자)

채점기는 '새 가게(빈 저장소)'에서 위에서부터 차례대로 요청을 보낸다.
→ 앞 줄의 요청이 뒤 줄의 결과를 바꿀 수 있다! (주문이 생기면 404가 200이 됨)
"""

# TODO: 한 줄에 튜플 하나씩, 8줄 이상
MY_REQUESTS = [
    ("GET", "/health", "good", 200),
    ("POST", "/orders", None, 401),
    ("POST", "/orders", "wrong", 401),
    ("GET", "/orders?limit=5", "good", 200),
    ("POST", "/orders/abc", "good", 405),
    ("GET", "/orders/abcd", "good", 422),
    ("GET", "/orders?limit=200", "good", 422),
    ("GET", "/orders/1", "good", 404),
    ("POST", "/orders", "good", 202),
    ("GET", "/orders/1", None, 200)
]
