# DevSquad AI

A three-agent collaborative software development system
that converts feature requests into Python implementations,
executes pytest in an isolated Docker sandbox, and uses
structured QA feedback to drive iterative self-correction.

Developed for AD331 — Artificial Intelligence.

## Technology Stack

- Python 3.11 and uv
- OpenAI API (GPT-4.1-mini by default)
- Pydantic structured artifacts
- Streamlit
- Docker and Docker Compose
- pytest

## System Architecture

```mermaid
flowchart TD
    U[User Feature Request] --> S[Product Spec Agent]
    S --> C[Coder Agent]
    C --> X[Isolated Docker pytest]
    X --> Q[Reviewer / QA Agent]
    Q --> G{Convergence Gate}
    G -->|Tests pass and no defects| O[Converged]
    G -->|Revision needed and cycles remain| C
    G -->|Fourth unsuccessful cycle| T[Terminate]
```

## Agent Responsibilities

| Agent | Responsibility | Structured Output |
|---|---|---|
| Product Spec | Requirements, interfaces and acceptance criteria | SpecArtifact |
| Coder | Implementation, pytest generation and repairs | CodeArtifact |
| Reviewer / QA | Sandbox execution and independent code review | QAReport |

The orchestrator passes the specification, latest code
artifact and latest QA report to the Coder Agent rather
than accumulating the entire conversation history.

## Prerequisites

- Python 3.11
- uv
- Docker Desktop with Docker Compose
- OpenAI API key

## Environment Configuration

Copy `.env.example` to `.env` on first setup and supply
your API key. Never commit the populated `.env` file.

| Variable | Purpose |
|---|---|
| OPENAI_API_KEY | Required OpenAI API credential |
| OPENAI_MODEL | Model identifier; defaults to gpt-4.1-mini |
| TMPDIR | Shared temporary directory for container deployment |

## Installation

Run from the repository root:

```bash
uv sync
mkdir -p .sandbox-work
docker compose build
```

For first-time credential configuration only:

```bash
cp .env.example .env
```

Edit `.env` locally to supply your API key.

## Run with Docker

```bash
docker compose up -d app
docker compose ps
```

Open http://localhost:8501.

## Run Locally

Stop the Docker-hosted UI first if it is running.

```bash
docker compose stop app
uv run streamlit run src/app.py
```

Docker must remain available because generated code
is executed inside the sandbox container.

## Regression Testing

Local:

```bash
uv run pytest -v
```

Docker:

```bash
docker compose run --rm app python -m pytest -v
```

## Acceptance-Test Modes

### AI-generated tests (default)

The Coder Agent generates an implementation and pytest
suite. The Reviewer executes the generated tests inside
the Docker sandbox. The initial acceptance suite is
frozen across subsequent repair iterations.

### Reference tests (optional)

For the Token Bucket demonstration, users may explicitly
select seven independently reviewed deterministic tests.

The original AI-generated tests are retained and displayed
separately but are not executed as the acceptance gate
in reference mode.

The Coder Terminal identifies the active test source.

Reference tests cover allowance, exhaustion, deterministic
refill, fractional refill, burst capacity, thread safety
and token accounting.

## Demonstration Workflows

### Generated-test workflow

Leave both checkboxes unchecked and launch the squad.

### Clean reference-test workflow

1. Retain the default Token Bucket request.
2. Enable independently reviewed reference tests.
3. Leave defect injection unchecked.
4. Launch the development squad.

### Intentional defect and automated repair

1. Retain the default Token Bucket request.
2. Enable independently reviewed reference tests.
3. Enable first-pass logic defect injection.
4. Launch the development squad.

The injected defect forces TokenBucket.allow to return
False during the first iteration. Pytest detects incorrect
behavior and the Reviewer supplies repair feedback.

## Convergence and Iteration Bound

Convergence requires successful physical pytest execution
and no outstanding reviewer feedback.

The orchestrator allows at most four coding and review
iterations. It stops immediately on PASSED or terminates
with MAX_CYCLES_EXCEEDED after four unsuccessful cycles.

## Sandbox Security

Generated code runs in a separate Docker container with:

- Network disabled
- Read-only filesystem and source mount
- Non-root execution
- All Linux capabilities dropped
- No-new-privileges security option
- 256 MB memory limit
- One CPU limit
- 32-process limit
- Restricted temporary filesystem
- 10-second execution timeout
- Bounded captured output
- Container cleanup after execution

The trusted application container accesses the Docker
socket and a shared temporary directory. The generated-code
sandbox receives neither the Docker socket nor API secrets.

This architecture is intended for trusted local development,
not public multi-tenant deployment. Docker isolation reduces
risk but is not a guarantee against malicious code or
container-runtime vulnerabilities.

## Observed Live Results

These results were captured before the final UI change
that made reference mode explicitly selectable.

| Demonstration | Result |
|---|---|
| Initial generated-test run | Terminated after four cycles; 1/5 tests passed |
| Improved generated-test prompts | Terminated after four cycles; 11/12 tests passed |
| Clean reference-test run | Converged at iteration 3; 7/7 tests passed |
| Intentional defect injection | Converged at iteration 4; 7/7 tests passed |

The intentional defect was successfully repaired by
iteration two. Additional iterations occurred because
the Reviewer returned positive observations instead of
an empty defect list.

## Limitations

- Generated acceptance tests may contain incorrect
  expectations or incomplete coverage.
- Freezing tests protects against silent weakening but
  does not establish their correctness.
- Reference tests are specific to the Token Bucket demo.
- Passing reference tests does not prove every generated
  specification requirement has been satisfied.
- Reviewer output can cause unnecessary revision cycles.
- Pytest counts are parsed from output and are best-effort.
- Live model responses and convergence are not deterministic.

## Audit and Evidence

The genuine initial AI-generated implementation is
preserved under the Git tag `ai-generated-baseline`.

See `ai_prompt_log.md` for observed defects, corrections,
before-and-after comparisons and remaining limitations.

See `evidence/` for regression logs, screenshots,
integration failures and successful live demonstrations.

## Shutdown

```bash
docker compose down
```

## Final Regression and Generated-Test Verification

- Local regression: 13/13 passed (14.05 seconds).
- Docker regression: 13/13 passed (14.66 seconds).
- Live LRU Cache demonstration: 10/10 AI-generated
  acceptance tests passed in 0.02 seconds.
- Active test source: GENERATED.
- Convergence: 1 of 4 iterations.
- Final QA status: PASSED.
- Outstanding reviewer feedback: none.

The LRU Cache demonstration verifies successful execution
of AI-generated tests without reference-test substitution.
