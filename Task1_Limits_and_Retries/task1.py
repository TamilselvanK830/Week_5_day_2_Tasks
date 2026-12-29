from tenacity import (
    retry,
    wait_exponential,
    stop_after_attempt,
    retry_if_exception,
)
class APIError(Exception):
    def __init__(self, status_code):
        self.status_code = status_code
        super().__init__(f"API Error: {status_code}")

def should_retry(exception):
    return (
        isinstance(exception, APIError)
        and (
            exception.status_code == 429
            or 500 <= exception.status_code <= 599
        )
    )

def log_retry(retry_state):
    attempt = retry_state.attempt_number
    wait_time = retry_state.next_action.sleep

    error = retry_state.outcome.exception()

    print(
        f"Attempt {attempt} failed "
        f"({error.status_code}) -> wait {wait_time:g} s"
    )

mock_attempts = 0
@retry(
    wait=wait_exponential(min=1, max=20),
    stop=stop_after_attempt(5),
    retry=retry_if_exception(should_retry),
    before_sleep=log_retry,
    reraise=True,
)
def mock_llm_call():
    global mock_attempts
    mock_attempts += 1

    if mock_attempts <= 2:
        raise APIError(429)

    return "LLM response generated successfully!"

def test_no_retry(status_code):
    attempts = 0

    @retry(
        wait=wait_exponential(min=1, max=20),
        stop=stop_after_attempt(5),
        retry=retry_if_exception(should_retry),
        before_sleep=log_retry,
        reraise=True,
    )
    def mock_error_call():
        nonlocal attempts
        attempts += 1
        raise APIError(status_code)

    try:
        mock_error_call()
    except APIError as error:
        print(
            f"Error {error.status_code}: "
            f"No retry. Total attempts: {attempts}"
        )

if __name__ == "__main__":

    print("=" * 50)
    print("RATE LIMITS AND RETRIES")
    print("=" * 50)

    print("\nTest 1: Simulating 429 errors")

    try:
        result = mock_llm_call()
        print(f"Attempt {mock_attempts} succeeded")
        print(result)
    except APIError as error:
        print(f"Request failed: {error}")
