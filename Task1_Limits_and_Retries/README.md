Task 3 – Rate Limits and Retries
## Objective
Handle API rate limits and temporary server errors using Tenacity retry logic.

## Retry Configuration
- `wait_exponential(min=1, max=20)`: Increases the waiting time exponentially.
- `stop_after_attempt(5)`: Allows a maximum of five attempts.
- Retry only on HTTP 429 and 5xx errors.
- HTTP 400 and 401 errors are not retried.

## Exponential Backoff and Jitter

1. Exponential backoff increases the waiting time after each failed request.
2. For example, the wait times can be 1, 2, 4, and 8 seconds.
3. Jitter adds a small random delay to prevent many clients from retrying simultaneously.
4. This reduces server load and helps avoid repeated rate-limit errors.

## Test Results

- 429: Failed twice, then succeeded on the third attempt.
- 400: No retry; only one attempt.
- 401: No retry; only one attempt.

## Run

```powershell
py task1.py
```

## Note
This task uses a mock LLM function to demonstrate retry behavior without consuming OpenAI API credits. It does not make a live API request.