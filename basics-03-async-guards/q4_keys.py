"""
Q4. 꼭 있어야 하는 키 vs 없어도 되는 키 (기초 03 ⑤)

make_service(entry): 설정 dict 하나를 정리된 dict 로 만든다.

    꼭 있어야 함 (없으면 KeyError 로 '바로' 터져야 한다 → [키] 로 꺼내기)
        "name", "url"
    없어도 됨 (없으면 기본값 → .get(키, 기본값))
        "timeout"  기본값 3.0
        "tags"     기본값 [] (빈 리스트)

    make_service({"name": "LMS", "url": "http://x/health"})
        →  {"name": "LMS", "url": "http://x/health", "timeout": 3.0, "tags": []}
    make_service({"name": "LMS"})
        →  KeyError!  (url 이 빠진 설정은 조용히 넘어가면 안 된다)

load_all(entries): entries 의 dict 들을 하나씩 make_service 로 정리해서 리스트로
    하나라도 잘못되면 그 KeyError 가 그대로 밖으로 나가야 한다 (try 로 삼키지 않기!)
"""


def make_service(entry: dict) -> dict:
    # TODO 1: name 과 url 은 entry["..."] 로 꺼낸다.
    name = entry["name"]
    url = entry["url"]

    # TODO 2: timeout 과 tags 는 entry.get("...", 기본값) 으로 꺼낸다.
    timeout = entry.get("timeout", 3.0)
    tags = entry.get("tags", [])

    # TODO 3: 네 개를 dict 로 묶어서 return 한다.
    #         키 이름: "name", "url", "timeout", "tags"
    return {"name": name, "url": url, "timeout": timeout, "tags": tags}
    # pass  # 코드 작성 후 삭제


def load_all(entries: list[dict]) -> list[dict]:
    # TODO 4: 빈 리스트를 만들고, entries 를 하나씩 make_service 로 바꿔 append 한 뒤 return
    serivces = []
    for entry in entries:
        serivces.append(make_service(entry))
    return serivces
    # pass  # 코드 작성 후 삭제
