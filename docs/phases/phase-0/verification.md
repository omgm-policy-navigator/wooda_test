# Phase 0 Verification

## Environment Checked

- Branch: `phase-0-planning-baseline`
- SQLAlchemy models: not present in Phase 0
- Alembic migrations: not present in Phase 0
- Compose files: not present in Phase 0
- Ruff configuration/dependency: not present in Phase 0

## Commands Run

```powershell
.\.venv\Scripts\python.exe -m pytest -p no:cacheprovider
```

Result: passed. `13 passed, 1 warning`.

Warning: FastAPI/Starlette TestClient reports an `httpx` deprecation warning. This is not blocking Phase 0.

```powershell
git diff --check
```

Result: passed with no whitespace errors.

```powershell
.\.venv\Scripts\python.exe -m pip show ruff sqlalchemy alembic
```

Result: packages not found. This confirms lint, ORM, and migration toolchains are not part of Phase 0 yet.

## Cross-Review Checklist

- DB ERD baseline: `docs/contracts/database.md`, `docs/data-design.md`
- REST API baseline: `docs/contracts/api.md`
- System architecture baseline: `docs/system-architecture.md`, `docs/architecture.md`
- RAG/LLM baseline: `docs/contracts/rag-llm.md`
- Security baseline: `docs/security.md`

## Not Run

```powershell
docker compose -f compose.yaml -f compose.dev.yaml config
```

Reason: `compose.yaml` and `compose.dev.yaml` are not present.

```powershell
docker compose -f compose.yaml -f compose.dev.yaml run --rm backend alembic upgrade head
```

Reason: Compose files, Alembic config, SQLAlchemy models, and migrations are not present in Phase 0.

```powershell
docker compose -f compose.yaml -f compose.dev.yaml run --rm backend ruff check app tests
```

Reason: Compose files and Ruff toolchain are not present in Phase 0.

## Code Review Follow-up Checks

- P1-1 secret/generated file ignore rules are covered by `tests/test_security_baseline.py`.
- P1-2 pgvector bootstrap SQL is covered by `tests/test_security_baseline.py`.
- P2-1 FastAPI app factory shape is covered by `tests/test_app_factory.py`.
- P2-2 Vite API base URL contract is covered by `tests/test_frontend_contract.py`.
- P1-1 pgvector `vector(1024)` DDL contract is covered by `tests/test_rag_database_contracts.py`.
- P1-2 FK cascade contract is covered by `tests/test_rag_database_contracts.py`.
- P2-1 strict Pydantic DTO contract is covered by `tests/test_schema_contracts.py`.
- P2-2 LLM/vector store abstract interface contract is covered by `tests/test_rag_database_contracts.py`.
