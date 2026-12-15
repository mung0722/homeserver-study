// Q4. innerHTML 대신 textContent (Task 12 퀴즈 Q2)
//
// 로그나 과제 제목처럼 '남이 쓴 글자'를 화면에 넣을 때가 있다.
// 그 글자에 HTML 이 섞여 있으면?
//     innerHTML   -> 브라우저가 HTML 로 '해석하고 실행'한다  (XSS 공격이 통한다)
//     textContent -> 그냥 '글자'로 보여 준다                 (안전)
//
// showMessage(elementId, message)
//     message 를 '글자 그대로' 보여 준다.
//     "<b>굵게</b>" 를 넣으면 굵은 글씨가 아니라 <b>굵게</b> 라는 글자가 보여야 한다.
//
// 아래 코드는 동작은 하지만 위험하다. 고쳐 보자.

function showMessage(elementId, message) {
    const element = document.getElementById(elementId);

    // FIX: 이 줄이 위험하다. 안전한 방법으로 바꾼다
    // element.innerHTML = message;
    element.textContent = message;
}
