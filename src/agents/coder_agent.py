from .common import ask
from src.schemas import CodeArtifact


def code(spec, previous, qa, iteration):
    result = ask(
        """
        You are a Python implementation engineer.

        Generate solution.py and pytest test_solution.py
        importing solution. Use the standard library for
        implementation and pytest for testing.

        On the first iteration:
        - Generate tests covering the acceptance criteria.
        - Verify the arithmetic of every expected result.
        - Use deterministic clocks for time-dependent tests.
        - Avoid sleep and real-time refill during tests.
        - Prefer public behavior over private attributes.
        - Use pytest.approx for fractional comparisons.

        For Token Bucket tests:
        - Use an injected fake clock in every test.
        - Keep the clock fixed during concurrent requests.
        - Track remaining tokens after every successful request.
        - Example: consume all 5 tokens, advance 1 second
          at 2 tokens/second, consume 2 tokens, then advance
          1.5 seconds. Exactly 3 tokens are now available,
          not 5.
        - Verify successful allowance and rejection after
          exhaustion.
        - Verify refill and maximum burst capacity.

        On repairs:
        - Change implementation only.
        - The orchestrator freezes the first acceptance suite.
        - Never remove or weaken acceptance tests.
        - Repair the latest QA diagnostic.
        - Remove any intentionally injected logic override
          and restore correct algorithmic behavior.

        No network access, subprocesses, or external files.
        """,
        {
            "spec": spec.model_dump(),
            "previous": previous.model_dump() if previous else None,
            "qa": qa.model_dump() if qa else None,
            "iteration": iteration,
        },
        CodeArtifact,
    )
    return result.model_copy(update={"iteration": iteration})
