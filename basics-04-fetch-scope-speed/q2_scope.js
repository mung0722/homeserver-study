// Q2. 함수 밖의 코드는 파일을 읽자마자 실행된다 (Task 12 퀴즈 Q4)
//
// 이 파일은 지금 '터진' 상태다. 브라우저에서 열면 Console 에 이렇게 뜬다.
//     ReferenceError: data is not defined
// 에러가 난 줄 아래는 실행되지 않아서, 맨 아래의 '시작' 코드도 돌지 못한다.
//
// 할 일
//     FIX 1: 터지는 줄을 알맞은 자리로 '옮긴다' (새로 쓰는 것이 아니라 옮기기)
//     FIX 2: 맨 아래 '시작' 부분에 showCount 를 부르는 줄을 쓴다
//            보여 줄 값: { count: 3, total: 10 }
//
// 다 고치면 화면에 "3개" 와 "합계 10" 이 나와야 한다.

function setText(elementId, text) {
    const element = document.getElementById(elementId);
    element.textContent = text;
}

function showCount(data) {
    setText("count", `${data.count}개`);
    setText("total", `합계 ${data.total}`);
}

// FIX 1: 이 줄은 왜 터질까? data 는 어디에서만 있을까?
// setText("total", `합계 ${data.total}`);


// 시작
// FIX 2: 여기에 showCount 를 부르는 줄을 쓴다
showCount({count: 3, total: 10})