# 시험 7회차 답안지

## A1
- (1) ㉠ / ㉡ / ㉢ / ㉣ / ㉤: [Unit] / [Service] / [Install] / [Service] / [Unit]
- (2): [Install]
- (3) enable / start / enable --now: 설정 / 시작 / 지금 설정

## A2
- (1): O
- (2): X
- (3): O
- (4): X
- (5): O
- (6): 재부팅은 서비스를 껏다가 다시 켜는 것이고, 재시작은 서비스 하나만 다시 시작하는 것

## A3
- (1): systemctl daemon-reload lms-api
- (2): systemctl restart lms-api
- (3): systemctl daemon-reload lms-api --now presistent True
- (4): 켜짐. presistent true로 설정되어 있기때문에
- (5): 안켜짐.

## A4
- (1) ㉠ / ㉡ / ㉢ / ㉣: simple / oneshot / simple / oneshot
- (2): oneshot으로 설정이 되어있기 때문에 curl가 끝날 때까지 기다렸다가 주기때문에

## A5
- (1) ㉠: 매일, 06시30분
- (1) ㉡: 월요일, 금요일, 18시마다
- (1) ㉢: 매일 08시, 20시마다
- (2) 몇 번 / 다음 실행: 1번 실행 / 08시
- (3): 실행되지않고 08시까지 기다림

## A6
- (1): 성공
- (2): 성공
- (3): 실패
- (4): 실패
- (5): 성공
- (6): 5

## A7
- (1): X
- (2): O
- (3): O
- (4): O
- (5): O / X
- (6): 전부 열고 위험한 것만 막으면 취약점이 생기기때문에

## A8
- (1): systemctl status lms-api
- (2): ?
- (3): ?
- (4): systemctl status timer lms-sync
- (5): systemctl status -f
- (6): 로그 확인

## A9
- (1): 테스트 자체를 하지 않음. 테스트 자체를 하지 않기때문에 타인이 코드를 지워도 테스트에서 잡지를 못함
- (2): 브라우저가 utf-8인 것을 모르기 때문에 한글이 깨짐. 미들웨어를 통해 이 JSON은 charset=utf-8인 것을 알려주어 브라우저에서 제대로 작동하게 됨
