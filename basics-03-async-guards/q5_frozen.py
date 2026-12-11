"""
Q5. 얼린 dataclass (기초 03 ⑥)

Point: x, y 두 개의 int 필드를 가진 '얼린' dataclass
    Point(1, 2) == Point(1, 2)   → True   (dataclass 가 == 를 만들어 준다)
    p.x = 5                      → 에러!  (얼렸으니까)

moved(point, dx, dy): point 를 '바꾸지 않고', 옮긴 '새' Point 를 돌려준다
    p = Point(1, 2)
    q = moved(p, 10, 0)    →  q == Point(11, 2),  p 는 여전히 Point(1, 2)
"""
from dataclasses import dataclass


# TODO 1: @dataclass(frozen=True) 를 붙인 class Point 를 만든다.
#         필드: x: int, y: int
@dataclass(frozen=True)
class Point:
    x: int
    y: int


def moved(point, dx: int, dy: int):
    # TODO 2: point.x + dx, point.y + dy 로 새 Point 를 만들어 return 한다.
    #         (point.x = ... 처럼 고치려고 하면 에러가 난다!)
    new_x = point.x + dx
    new_y = point.y + dy
    return Point(new_x, new_y)
    # pass  # 코드 작성 후 삭제
