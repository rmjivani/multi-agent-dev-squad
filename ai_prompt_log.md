# AI generation and audit log
## Initial request
Build the AD331 three-agent software development squad according to the uploaded assignment, using Python 3.11, uv, typed Pydantic artifacts, a four-attempt custom orchestrator, Streamlit, Docker-isolated pytest, and an adversarial defect demonstration.

## Initial output
The initial project files accompanying this log are the generated baseline. Preserve them in the initial Git commit before making corrections.

## Pending human verification and audit
Inspect the bug injection mechanism, pytest summary parsing, subprocess output limits, container cleanup, and whether generated tests can be weakened during refinement. Record actual findings and before/after diffs after inspection. No tests or live API runs have yet been verified.

## Baseline verification and correction batch
Student baseline run: 8 passed in 12.28 seconds on macOS (evidence/03_baseline_pytest.txt).
- Test integrity: before, `artifact=coder(spec,artifact,qa,iteration)` accepted replacement tests every cycle. After, `acceptance_tests` retains the first test suite and `model_copy` restores it on each cycle. Initial generated tests can still be incomplete.
- Output: before, `subprocess.run(...capture_output=True...)` buffered all output before slicing. After, a reader drains 4096-byte chunks and retains only the last 12000 bytes. Cleanup exceptions no longer mask the original result.
- Telemetry: before, counts came from a fixed second-to-last line. After, the last matching summary line is used. Counts remain best-effort text parsing, not trusted proof; physical exit code controls test success.
- Injection: before, appended RuntimeError caused an import failure. After, TokenBucket.allow always returns False on the first attempt. This demonstration requires the specified TokenBucket interface.
- Deployment: before, Compose built only the sandbox. After, a separate app image runs Streamlit and invokes the Docker engine. The trusted app has Docker socket access (host-equivalent privilege); generated code does not. Local development only.
- Tests: added SpecArtifact and QAReport validation and frozen-test regression.
Final verification pending; compare against `git diff ai-generated-baseline`.

## Integration Audit: Invalid Frozen Acceptance Tests

### Observed failure

The first live Token Bucket run, with bug injection disabled,
terminated after four iterations. The final generated test
suite reported four failures and one passing test.

### Root causes

1. Exact floating-point assertions used a real-time clock.
2. An exhaustion test expected exactly zero tokens despite
   fractional replenishment.
3. A deterministic refill test expected five tokens when
   only three were available after previous consumption.
4. A concurrency test allowed real-time replenishment while
   assuming that only the initial token balance was available.

### Before

The Spec Agent requested deterministic acceptance criteria
without detailed timing and arithmetic constraints.

The Coder Agent generated and preserved acceptance tests
without explicit deterministic-clock requirements.

### After

Both agents now receive explicit instructions for deterministic
clock injection, correct token accounting, concurrency testing,
and floating-point comparisons.

The original acceptance-test freezing mechanism remains intact.

### Limitation

Freezing acceptance tests prevents silent test weakening,
but it cannot guarantee that the initial generated tests
are correct. Prompt improvements reduce this risk without
eliminating it. Invalid acceptance suites require independent
review rather than arbitrary implementation changes.

### Evidence

- evidence/05_max_cycles_termination.png
- evidence/06_initial_qa_failure.rtf

Post-correction live verification is pending.

## Second Integration Audit: Acceptance Test Reliability

The second live run improved from 1/5 passing generated
tests to 11/12, but again reached the four-cycle limit.

The remaining failure concerned incorrect token accounting.
The Reviewer Agent identified an invalid test expectation,
but the frozen acceptance suite prevented correction.

### Architectural correction

The Token Bucket demonstration now uses seven independently
reviewed deterministic reference tests. AI-generated tests
remain in the artifact for transparency but are not executed
as the acceptance gate in reference mode.

Other requests retain the generated acceptance-test workflow.

The active suite remains frozen across iterations.
The physical pytest exit code and independent code review
remain mandatory convergence gates.

### Limitations

The reference suite is specific to the Token Bucket demo.
Passing it does not establish correctness for arbitrary
generated programs. Generated tests are retained but are
not claimed to have passed in reference mode.

Evidence:
- evidence/07_second_qa_failure.rtf
- evidence/11_acceptance_test_audit.txt
- evidence/12_reference_test_integration.txt

Live verification of this correction is pending.

## Live Verification Results

The deterministic reference-test correction was verified
with two successful live OpenAI-powered demonstrations.

### Clean convergence

- Iteration 1: 7/7 tests passed; reviewer requested revision.
- Iteration 2: 6/7 tests passed; burst-capacity regression.
- Iteration 3: 7/7 tests passed; empty reviewer feedback.
- Final status: PASSED.

Evidence:
- evidence/08_clean_convergence.png
- evidence/09_clean_convergence_qa.rtf

### Intentional defect injection

- Iteration 1: 0/7 tests passed.
- Reviewer identified the injected allow-method override.
- Iteration 2: 7/7 tests passed after automated repair.
- Iteration 3: 7/7 tests passed.
- Iteration 4: 7/7 tests passed; empty reviewer feedback.
- Final status: PASSED.

Evidence:
- evidence/10_bug_injection_convergence.png
- evidence/11_bug_injection_qa.rtf

### Reviewer-output reliability finding

The Reviewer occasionally returned positive observations
in its defect list. Because convergence requires an empty
defect list, these observations triggered unnecessary
revision cycles.

This limitation was observed in both successful live runs.
It is documented rather than concealed or described as
necessary implementation repair.

## Final Integration Audit and Corrections

### Acceptance-test transparency

Before:
Token Bucket requests automatically selected reference
tests, and the interface did not identify test provenance.

After:
AI-generated tests are the default execution mode.
Reference tests require explicit user selection.
The Coder Terminal labels the active test source and
displays retained AI-generated tests separately.

The generated-test execution path is preserved because
the assignment requires execution of AI-generated pytest
suites. Reference-mode results are not represented as
successful execution of AI-generated tests.

### Additional regression coverage

Added targeted tests for explicit test-mode selection,
acceptance-suite freezing, preservation of generated
test artifacts and rejection of unrelated reference-mode
requests.

### Repository housekeeping

Removed .DS_Store from Git tracking and added it to
.gitignore. The populated .env file, virtual environment
and temporary sandbox directory remain excluded.

Final post-correction regression verification is pending.

## Final Post-Correction Verification

December 8, 2026

Both local and Docker regression suites passed all
13 tests after explicit test-mode selection was added.

A live LRU Cache request was submitted with reference
tests and defect injection disabled.

The Coder Agent generated an OrderedDict-based
implementation and ten deterministic pytest tests.

Results:
- Active test source: GENERATED.
- Tests passed: 10/10.
- Failed tests: 0.
- Pytest execution time: 0.02 seconds.
- Convergence: iteration 1 of 4.
- Reviewer feedback: empty.
- Final status: PASSED.

The generated suite does not explicitly test invalid
constructor capacities, which remains a coverage limitation.

Evidence:
- evidence/12_final_local_pytest.png
- evidence/13_final_docker_pytest.png
- evidence/14_final_application_interface.png
- evidence/15_generated_tests_convergence.png
- evidence/16_generated_tests_coder.rtf
- evidence/17_generated_tests_qa.rtf
