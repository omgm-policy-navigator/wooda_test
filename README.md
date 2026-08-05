# OMGM Policy Navigator

FastAPI backend for helping newlywed and soon-to-be-married Seoul households understand eligible public policies, missing conditions, application timing, and official next actions.

## Start

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
uvicorn policy_navigator.main:app
```

Health check: `http://127.0.0.1:8000/api/v1/health`

For auto-reload during development, run `uvicorn policy_navigator.main:app --reload`.

## Test

```powershell
pytest
```

## Lint

```powershell
ruff check src/backend src/ai-engine tests
```

## Docs

- [Product Idea](docs/product-idea.md)
- [User Scenarios](docs/user-scenarios.md)
- [Requirements](docs/requirements.md)
- [API Contract](docs/contracts/api.md)
- [Database Contract](docs/contracts/database.md)
- [RAG and LLM Contract](docs/contracts/rag-llm.md)
- [Phase 0 Plan](docs/phases/phase-0/plan.md)
- [Phase 1 Plan](docs/phases/phase-1/plan.md)
- [Security](docs/security.md)
- [Data Design](docs/data-design.md)
- [Database Setup](docs/database.md)
- [System Architecture](docs/system-architecture.md)
- [Repository Architecture](docs/architecture.md)
- [Development](docs/development.md)
- [Architecture Decisions](docs/decisions.md)
- [Troubleshooting](docs/troubleshooting.md)
