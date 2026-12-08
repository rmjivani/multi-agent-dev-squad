from src.agents.spec_agent import specify
from src.agents.coder_agent import code
from src.agents.reviewer_agent import review
from src.reference_tests import TOKEN_BUCKET_TESTS

MAX_ITERATIONS = 4


def execute(
    request,
    inject=False,
    emit=lambda *args: None,
    spec_agent=specify,
    coder=code,
    reviewer=review,
    use_reference_tests=False,
):
    token_bucket_request = (
        "token bucket" in request.lower()
        and "tokenbucket" in request.lower()
    )
    reference_mode = use_reference_tests and token_bucket_request

    if use_reference_tests and not token_bucket_request:
        raise ValueError("Reference tests require a TokenBucket request.")

    if inject and not token_bucket_request:
        raise ValueError("Defect injection requires a TokenBucket request.")

    spec_request = request

    if reference_mode:
        spec_request += (
            "\nUse TokenBucket(capacity, refill_rate, clock). "
            "The clock is a callable returning seconds. "
            "Use allow(tokens=1) returning bool. "
            "Start full and cap refill at capacity."
        )

    spec = spec_agent(spec_request)
    emit("spec", spec)

    artifact = qa = None
    acceptance_tests = None

    for iteration in range(1, MAX_ITERATIONS + 1):
        artifact = coder(spec, artifact, qa, iteration)

        if acceptance_tests is None:
            if reference_mode:
                acceptance_tests = TOKEN_BUCKET_TESTS
            else:
                acceptance_tests = artifact.test_code

        artifact = artifact.model_copy(
            update={
                "generated_test_code": artifact.test_code,
                "test_source": (
                    "reference" if reference_mode
                    else "generated"
                ),
                "test_code": acceptance_tests,
                "iteration": iteration,
            }
        )

        if inject and iteration == 1:
            artifact = artifact.model_copy(
                update={
                    "implementation_code":
                        artifact.implementation_code
                        + "\n# Injected logic defect\n"
                        + "TokenBucket.allow = "
                        + "lambda self, *args, **kwargs: False\n"
                }
            )

        emit("code", artifact)
        qa = reviewer(artifact)

        if qa.status != "PASSED" and iteration == MAX_ITERATIONS:
            qa = qa.model_copy(
                update={"status": "MAX_CYCLES_EXCEEDED"}
            )

        emit("qa", qa)

        if qa.status == "PASSED":
            break

    return spec, artifact, qa
