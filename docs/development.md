# Development

## Local Setup

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Run

```powershell
uvicorn policy_navigator.main:app
```

Health check:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health
```

For auto-reload during active development:

```powershell
uvicorn policy_navigator.main:app --reload
```

## Test

```powershell
pytest
```

## Phase Tracking

Use this document for short-lived development notes only when they affect the current phase. Durable architecture decisions belong in `docs/decisions.md`, and operational fixes belong in `docs/troubleshooting.md`.

## Next Phase Inputs

- Confirm the initial PostgreSQL schema and migration tool.
- Add policy rule evaluation fixtures before implementing scoring.
- Define RAG document ingestion and administrator verification boundaries.

## Lint

```powershell
ruff check src/backend src/ai-engine tests
```
