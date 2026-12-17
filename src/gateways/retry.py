import asyncio
import random
from collections.abc import Awaitable, Callable
import time

import httpx

RETRYABLE_EXCEPTIONS = (httpx.ConnectError, httpx.ConnectTimeout, httpx.ReadTimeout)
RETRYABLE_STATUSES = frozenset({502, 503, 504})

MAX_ATTEMPTS = 3
BASE_DELAY = 0.05
MAX_DELAY = 1.0
DEADLINE = 3.0

def backoff_delay(attempt: int) -> float:
    """Capped exponential backoff with jitter"""
    ceiling = min(MAX_DELAY, BASE_DELAY * 2 ** attempt)
    return random.uniform(0, ceiling)

async def with_retry(send: Callable[[], Awaitable[httpx.Response]]) -> httpx.Response:
    deadline = time.monotonic() + DEADLINE
    last_error: Exception | None = None

    for attempt in range(MAX_ATTEMPTS):
        try:
            response = await send()
            if response.status_code not in RETRYABLE_STATUSES:
                return response
            last_error = httpx.HTTPStatusError(
                f'Retryable status code {response.status_code}',
                request=response.request,
                response=response,
            )
        except RETRYABLE_EXCEPTIONS as error:
            last_error = error

        delay = backoff_delay(attempt)
        if attempt == MAX_ATTEMPTS - 1 or time.monotonic() + delay >= deadline:
            break
        await asyncio.sleep(delay)

    raise last_error