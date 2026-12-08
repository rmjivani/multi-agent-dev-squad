# DevSquad AI — initial draft
Python 3.11, uv, OpenAI, Streamlit and Docker.

```mermaid
flowchart TD
 U[User] --> S[Spec Agent] --> C[Coder] --> X[Docker pytest] --> Q[QA Agent] --> G{Review gate}
 G -->|Pass| O[Output]
 G -->|Fail and attempts remain| C
 G -->|Fourth failure| T[Terminate]
```

## Setup
Install uv and Docker Desktop, start Docker, then run `uv sync`, copy `.env.example` to `.env`, and set your API key. Run `docker compose build`, `uv run pytest -v`, and `uv run streamlit run src/app.py` from the repository root.

## Contracts
SpecArtifact contains requirements, test cases and interfaces. CodeArtifact contains implementation and tests plus iteration. QAReport carries physical execution status, counts, output and review feedback. Only the latest code and QA report are sent to the coder with the specification.

## Security
Generated code runs in a separate unprivileged container with no network, read-only filesystem and source mount, memory/CPU/PID limits, dropped capabilities, and a 10-second subprocess timeout. This reduces risk but is not a guarantee against hostile code or Docker vulnerabilities. The UI runs on the host; Compose builds the sandbox only. Never mount secrets into the sandbox.

## Audit
See ai_prompt_log.md. This is the initial draft, not a verified final submission.
