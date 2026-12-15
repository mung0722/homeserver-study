// Q1. fetch 는 500 이어도 '성공'이다 (Task 12 퀴즈 Q1)
//
// fetch 는 서버가 '대답만 하면' 에러를 내지 않는다. 404, 500 도 대답이다.
// 그래서 대답이 괜찮은지(200번대인지)는 우리가 직접 확인해야 한다.
//
// getJson(url)
//     200번대 -> 받은 JSON 을 돌려준다
//     그 밖   -> Error("HTTP 500") 처럼 에러를 던진다 (500 자리에는 실제 상태 번호)
//
// checkServer(url)
//     getJson 으로 물어보고
//     성공하면     -> 받은 JSON 의 status 값을 돌려준다 (예: "ok", "degraded")
//     에러가 나면  -> "연결 안 됨" 을 돌려준다
//     (서버가 꺼져서 fetch 자체가 실패해도 "연결 안 됨")

async function getJson(url) {
    // TODO 1: fetch(url) 을 await 해서 response 에 담는다
    const response = await fetch(url);

    // TODO 2: response.ok 가 아니면 에러를 던진다
    //         throw new Error(`HTTP ${response.status}`);
    if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
    }
    // TODO 3: response.json() 을 await 해서 return 한다
    return await response.json();
}

async function checkServer(url) {
    // TODO 4: try { ... } 안에서
    //         getJson(url) 을 await 해서 data 에 담고, data.status 를 return 한다
    try {
        const data = await getJson(url);
        return data.status;
    }
    // TODO 5: catch (error) { ... } 에서 "연결 안 됨" 을 return 한다
    catch (error) {
        return "연결 안 됨";
    }
}
