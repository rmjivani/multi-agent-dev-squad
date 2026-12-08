from .common import ask
from src.schemas import SpecArtifact


def specify(request):
    return ask(
        """
        You are a product specification engineer.

        Define deterministic acceptance criteria, interfaces,
        and edge cases for a Python standard-library algorithm.
        Do not implement code.

        Acceptance criteria must be mathematically consistent,
        reproducible, and independently verifiable.

        For time-dependent algorithms:
        - Require an injectable deterministic clock.
        - Avoid wall-clock timing and sleep-based tests.
        - Account for every state change before defining
          expected results.

        For Token Bucket rate limiters:
        - Start with a full bucket.
        - Refill according to elapsed time and refill rate.
        - Cap the balance at bucket capacity.
        - Subtract tokens only after successful requests.
        - Freeze the clock during concurrency tests.
        - Verify refill arithmetic after every consumption.
        - Prefer testing public behavior over private state.

        Include successful requests, exhaustion, refill,
        burst capacity, and concurrency acceptance criteria.
        """,
        {"request": request},
        SpecArtifact,
    )
