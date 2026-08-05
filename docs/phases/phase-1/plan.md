# Phase 1 Plan

## Goal

Project the Phase 0 architecture into concrete backend and AI engine code boundaries, and establish independent local development and lint verification for both Python runtimes.

## Scope

- Keep this repository as the current monorepo workspace while creating split-ready runtime roots:
  - `src/backend` for the FastAPI backend-service boundary.
  - `src/ai-engine` for the Python RAG/Local LLM ai-engine boundary.
- Add independent `pyproject.toml` and `requirements*.txt` files for backend-service and ai-engine.
- Add Ruff configuration at the workspace root.
- Add backend `app`, `core`, `api`, `services`, `models`, and `schemas` module boundaries.
- Add ai-engine `core`, `interfaces`, `services`, and `models` module boundaries.
- Preserve Phase 0 contracts without implementing future DB, Alembic, RAG retrieval, or LLM runtime behavior.

## Out of Scope

- SQLAlchemy model implementation.
- Alembic migration implementation.
- Docker Compose runtime.
- RAG retrieval implementation.
- Local LLM/Ollama integration.
- Frontend React implementation.

## Completion Criteria

- Backend-service modules import successfully.
- AI-engine modules import successfully.
- Ruff check passes for `src/backend`, `src/ai-engine`, and `tests`.
- Pytest passes.
- `git diff --check` passes.
