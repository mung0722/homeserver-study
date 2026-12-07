# 시험 7회차 - systemd 서비스·타이머, 방화벽
범위: Task 7 (`deploy/lms-api.service`, `lms-sync.service`, `lms-sync.timer`, ufw) + 그날 만난 버그 두 개

채점:

```bash
source ~/homeserver/lms-api/.venv/bin/activate
```

```bash
cd ~/homeserver/study/exam-07-systemd-ufw
```

```bash
pytest -v
```

---

## 이번 시험의 주제: 🔧 systemd와 ufw를 파이썬으로 흉내 내기

Task 7에서는 설정 파일을 쓰고 명령을 쳤다. 이번에는 거꾸로, **systemd와 ufw가 속에서 하는 일**을 파이썬으로 직접 만들어 본다.

| 진짜 | 시험 |
|---|---|
| systemd가 `.service` 파일을 읽는 방법 | B1 `parse_unit` |
| 첫 실패 때의 `Missing argument 'APP'` | B1 `exec_args` |
| 내가 했던 실수들 (줄 중간 주석, 상대 경로, WantedBy 빠짐...) | B2 `check_service` |
| ufw가 들어오는 연결을 판정하는 방법 | B3 `is_allowed` |

---

## Part A. 개념 문제 → `answers.md`에 작성

**A1. 유닛 파일의 세 칸**

- (1) 아래 줄은 각각 `[Unit]`, `[Service]`, `[Install]` 중 어느 칸에 들어가는가?
    - ㉠ `After=network-online.target`
    - ㉡ `ExecStart=/home/.../uvicorn app.main:build_app --factory`
    - ㉢ `WantedBy=multi-user.target`
    - ㉣ `Restart=on-failure`
    - ㉤ `Description=LMS API`
- (2) `sudo systemctl enable lms-api`를 할 때 쓰이는 칸은?
- (3) `enable`, `start`, `enable --now`는 각각 무엇을 하는가?

**A2. `Restart=on-failure`**

각 경우에 systemd가 다시 켜는지 O/X로 답하시오.

- (1) `sudo kill -9`로 강제 종료
- (2) `sudo systemctl stop lms-api`
- (3) 프로그램이 에러로 죽음 (종료 코드 1)
- (4) 프로그램이 할 일을 다 하고 **정상 종료** (종료 코드 0)
- (5) 설정을 `Restart=always`로 바꾼 뒤 (2)를 하면?
- (6) "재부팅"과 "재시작"의 차이를 한 문장으로.

**A3. 무엇을 고쳤나에 따라 칠 명령**

각 상황에서 쳐야 할 명령을 **순서대로** 쓰시오. (`sudo`는 생략 가능)

- (1) `deploy/lms-api.service`의 `RestartSec`를 고쳤다.
- (2) `lms-api/app/main.py`의 파이썬 코드를 고쳤다.
- (3) `deploy/backup.timer`를 새로 만들어 `/etc/systemd/system/`에 링크했다. 지금 바로 켜고, 부팅 때도 켜지게 하고 싶다.
- (4) `sudo systemctl stop lms-api`를 한 뒤 재부팅하면, lms-api는 켜지는가? 이유는?
- (5) `sudo systemctl disable lms-api`를 한 뒤 재부팅하면?

**A4. `simple` vs `oneshot`**

- (1) 아래 프로그램에 맞는 Type은? (`simple` / `oneshot`)
    - ㉠ uvicorn 웹 서버
    - ㉡ DB 파일을 백업 폴더에 복사하고 끝나는 스크립트
    - ㉢ 디스코드에 계속 접속해 있는 봇
    - ㉣ `curl`로 `/sync`를 한 번 부르는 일
- (2) `sudo systemctl start lms-sync.service`를 치면 프롬프트가 curl이 **끝난 뒤에** 돌아온다. 왜인가?

**A5. 타이머**

- (1) 아래 `OnCalendar`를 우리말로 풀어 쓰시오.
    - ㉠ `*-*-* 06:30:00`
    - ㉡ `Mon,Fri *-*-* 18:00:00`
    - ㉢ `*-*-* 08,20:00:00`
- (2) `OnCalendar=*-*-* 08,20:00:00`, `Persistent=true`인 타이머가 있다. 엔백이가 **07:00부터 21:00까지** 꺼져 있다가 21:00에 켜졌다.
    - 켜지자마자 동기화가 **몇 번** 실행되는가?
    - 그다음 실행은 언제인가?
- (3) (2)에서 `Persistent=false`라면?

**A6. curl `-f`와 `lms-sync.service`의 결과**

`ExecStart=/usr/bin/curl -fsS -X POST -H "X-API-Key: ..." http://127.0.0.1:8001/sync`

각 경우에 `lms-sync.service`의 결과가 **성공**인지 **실패**인지 쓰시오.

- (1) 202를 받음
- (2) 401을 받음
- (3) 409를 받음
- (4) lms-api가 꺼져 있어서 연결 자체가 안 됨 (`Connection refused`)
- (5) 202를 받았는데, 그 뒤 백그라운드에서 LMS 로그인이 실패
- (6) `-f`를 빼면 (1)~(5) 중 결과가 바뀌는 것은?

**A7. 방화벽**

```
Default: deny (incoming), allow (outgoing)
Anywhere on tailscale0     ALLOW IN    Anywhere
22/tcp                     ALLOW IN    192.168.219.0/24
```

엔백이의 Wi-Fi 주소는 `192.168.219.108`, Tailscale 주소는 `100.83.59.103`이다. 각 접속이 되는지 O/X로 답하시오.

- (1) 집 Wi-Fi의 폰 → `http://192.168.219.108:8001/docs`
- (2) 집 Wi-Fi에 놀러 온 친구 노트북 → `ssh mung0722@192.168.219.108`
- (3) Tailscale이 켜진 Mac (학교) → `http://100.83.59.103:3001`
- (4) 엔백이의 `lms-sync` → `http://127.0.0.1:8001/sync`
- (5) `192.168.219.0/24`에 `192.168.219.250`은 포함되는가? `192.168.220.5`는?
- (6) "전부 막고 필요한 것만 연다(default deny)"가 "전부 열고 위험한 것만 막는다"보다 나은 이유는?

**A8. 고장 났을 때 칠 명령**

명령을 쓰시오.

- (1) lms-api가 살아 있는지 상태 보기
- (2) lms-api의 마지막 30줄 로그 보기
- (3) lms-api의 로그를 **실시간으로** 계속 보기 (힌트 참고)
- (4) lms-sync 타이머의 다음 실행 시각 보기
- (5) 실패한 유닛 목록 보기
- (6) `status`가 `activating (auto-restart)`이다. 가장 먼저 무엇을 해야 하는가?

**A9. 그날의 버그**

- (1) 테스트 함수 이름을 `text_json_...`으로 쓰면 pytest 결과는 어떻게 되는가? 왜 위험한가?
- (2) 한글이 curl에서는 멀쩡한데 브라우저에서만 깨진 이유는? 어떻게 고쳤나?

---

## Part B. 코딩 문제 → `q*.py`의 `# TODO` 채우기

> 모든 코드는 **한줄코딩 금지**: 긴 호출은 인자 한 줄에 하나.
> 막히면 `~/homeserver/deploy/`의 진짜 파일들을 옆에 띄워 놓고 생각한다.

### B1. `q1_parse_unit.py` - 유닛 파일 읽기

1. `parse_unit(text) -> dict`
    - 결과 모양: `{"칸이름": {"키": "값", ...}, ...}`
    - 한 줄씩 읽으며 **앞뒤 공백을 지운 뒤**
        1. 빈 줄은 건너뛴다.
        2. `#` 또는 `;`로 **시작하는** 줄은 주석이라 건너뛴다.
        3. `[이름]` 줄은 지금 칸을 바꾼다. 처음 보는 칸이면 빈 dict를 만들고, 이미 있으면 **이어서** 쓴다.
        4. 아직 칸이 하나도 없으면 건너뛴다.
        5. `=`가 없으면 건너뛴다. (systemd도 이런 줄은 무시한다)
        6. 그 밖에는 **첫 번째 `=`**에서 나눠 key와 value를 만든다. 둘 다 앞뒤 공백을 지운다.
    - **줄 중간의 `#`은 지우지 않는다.** systemd처럼 값의 일부로 남긴다.
    - 예: `Environment=MODE=prod` → key `Environment`, value `MODE=prod`
2. `exec_args(units) -> list[str]`
    - `"Service"` 칸의 `"ExecStart"`를 공백으로 나눈 리스트
    - 칸이나 값이 없으면 `[]`
    - 첫 실패 때의 두 줄짜리 ExecStart를 넣으면 `[uvicorn 경로]` 하나만 나온다. **APP이 빠진 이유**를 코드로 확인할 수 있다.

### B2. `q2_check_unit.py` - 유닛 파일 검사기

`check_service(units) -> list[str]`: 문제를 찾아 **아래 순서대로** 메시지 리스트로 돌려준다. 문제가 없으면 `[]`.

1. `"Service"` 칸이 없으면 다른 건 보지 않고 `["[Service] 칸 없음"]`
2. ExecStart가 없으면 `"ExecStart 없음"`, `/`로 시작하지 않으면 `"ExecStart는 절대 경로여야 함"`
3. **모든 칸의 모든 값**을 (칸 순서, 키 순서대로) 보며 `#`이 들어 있으면 `f"줄 중간 주석: {키}"`
4. `Type`이 `"oneshot"`이 **아니면** (계속 떠 있는 서버라면):
    1. `WorkingDirectory`가 없으면 `"WorkingDirectory 없음"`
    2. `Restart`가 정확히 `"on-failure"`가 아니면 `"Restart=on-failure 없음"`
    3. `"Install"` 칸의 `WantedBy`가 없으면 `"WantedBy 없음"` (`Install` 칸 자체가 없어도)

> `lms-sync.service`(oneshot)는 WorkingDirectory, Restart, `[Install]`이 없어도 문제가 아니다. 왜 그런지 A2, A4와 함께 생각해 볼 것.

### B3. `q3_firewall.py` - 방화벽 경비원

연결(packet) 하나: `{"interface": "wlan0", "source": "192.168.219.20", "port": 22}`
규칙(rule) 하나: `{"interface": "tailscale0" 또는 None, "source": "192.168.219.0/24" 또는 None, "port": 22 또는 None}` (`None` = 아무거나)

1. `rule_matches(rule, packet) -> bool`: 규칙의 **문(interface), 출처(source), 포트(port)가 모두** 맞으면 True
    - 출처는 **글자 비교 금지**. 범위 안에 있는지를 `ipaddress`로 판정한다.
2. `is_allowed(rules, packet) -> bool`
    - interface가 `"lo"`(자기 자신)면 무조건 True
    - 규칙 중 **하나라도** 맞으면 True
    - 아무것도 안 맞으면 False (`default deny incoming`)
3. `MY_CASES`: `SERVER_RULES`(엔백이의 실제 규칙) 기준으로 `(interface, source, port, 정답)`을 6줄 이상 직접 쓴다.
    - 아래 다섯 경우가 **모두** 있어야 한다.
        - 집 LAN(`192.168.219.x`)에서 Wi-Fi 문(`wlan0`)으로 **22번**
        - 집 LAN에서 Wi-Fi 문으로 **22번이 아닌** 포트
        - **집 밖 주소**(예: `203.0.113.7`)에서 Wi-Fi 문으로
        - **Tailscale 문**(`tailscale0`)으로
        - **자기 자신**(`lo`, `127.0.0.1`)
    - 정답은 `True` / `False` (bool)

> 새 도구 / 다시 보기
> - `text.splitlines()` → 여러 줄 글자를 줄 단위 리스트로
> - `"a=b=c".split("=", 1)` → `["a", "b=c"]` (첫 번째 `=`에서만 나눔)
> - `line[1:-1]` → 첫 글자와 마지막 글자를 뺀 나머지 (`"[Service]"` → `"Service"`)
> - `import ipaddress`
>     - `ipaddress.ip_address("192.168.219.20")` → 주소 하나
>     - `ipaddress.ip_network("192.168.219.0/24")` → 주소 범위 (`.0`~`.255`)
>     - `주소 in 범위` → 범위 안에 있으면 True
> - `journalctl -u 이름 -f` → 로그를 실시간으로 계속 보여 준다 (`Ctrl+C`로 끝)
