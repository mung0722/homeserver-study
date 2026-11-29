"""
helpers.py - 이미 완성된 도우미 (수정 금지, 읽기만!)

lms-api의 errors.py와 '진짜 외부 서비스'를 흉내 낸다.
"""


class PlantError(Exception):
    """우리가 '예상한' 물주기 실패의 부모 (LmsError 역할)"""


class SensorError(PlantError):
    """흙 습도 센서를 읽지 못함 (ScrapeError 역할)"""


class PumpError(PlantError):
    """펌프가 고장남 (CalendarError 역할)"""


def send_report(message: str) -> None:
    """
    진짜 알림 서버로 메시지를 보낸다고 치는 함수.

    테스트에서 이 함수가 '진짜로' 불리면 안 된다!
    → 불리면 바로 에러를 내서 알려 준다. 테스트는 monkeypatch로 바꿔 끼워야 한다.
    """
    raise RuntimeError("진짜 알림 서버에 접속하려 함! (테스트에서는 바꿔 끼워야 함)")
