"""
B2. 실행하고 기록하기 - lms-api/app/job.py의 execute_and_record 응용

규칙은 문제지(README.md) B2 참고
"""
from helpers import PlantError


def execute_and_record(store, job) -> None:
    # TODO 1: job()을 try로 실행한다.
    try:
        result = job()
    # TODO 2: PlantError(와 자식들)
    #         → store.fail(에러이름, 메시지글자)  (힌트: type(error).__name__, str(error))
    except PlantError as error:
        error_type = type(error).__name__
        store.fail(error_type, str(error))
        return

    # TODO 3: 그 밖의 모든 에러
    except Exception as error:
        error_type = type(error).__name__
        store.fail(error_type, None)
        return
    #         → store.fail(에러이름, None)
    #         (TODO 2와 3의 순서를 잘 생각할 것!)

    # TODO 4: 성공했을 때만 store.finish(result)
    #         (실패를 기록한 뒤에는 여기까지 오면 안 된다)
    store.finish(result)

    # pass  # 코드 작성 후 삭제
