# Repository Guide

## Responsibility

This repository owns the backend service for the OMGM policy navigator MVP. It provides API boundaries, settings, logging, policy-domain logic, rule evaluation, and future persistence/RAG integration points.

## Architecture Rules

- `src/backend` owns the FastAPI backend package.
- `src/frontend` owns the future React/Vite application.
- `src/infra` owns future Docker, database, and deployment wiring.
- `src/ai-engine` owns the future Python RAG and Local LLM runtime boundary.

- Keep backend application assembly in `src/backend/policy_navigator/app`.
- Keep backend HTTP concerns in `src/backend/policy_navigator/api`.
- Keep backend settings and logging in `src/backend/policy_navigator/core`.
- Keep policy concepts and rule result types in `src/backend/policy_navigator/domain`.
- Keep future SQLAlchemy entities in `src/backend/policy_navigator/models`; never reuse them as API schemas.
- Keep use-case orchestration in `src/backend/policy_navigator/services`.
- Keep temporary backend seed data in `src/backend/policy_navigator/resources`; do not store real scraped policy corpora there.
- Route handlers should call services instead of owning domain decisions directly.
- Database, RAG, ingestion, and LLM integrations should be introduced behind adapters with tests before being used by routes.

## Code Standards

- Target Python 3.12.
- Run Ruff before pushing Python code changes.
- Prefer typed functions and Pydantic models at external boundaries.
- Load configuration from environment variables through `core.config`.
- Do not commit `.env`, virtual environments, logs, local data, build artifacts, or generated caches.
- Add comments only when they explain non-obvious policy or integration behavior.

## Test Standards

- Keep tests in `tests`.
- Add API tests for public endpoints and focused domain tests for rule evaluation.
- Tests should not require real external policy APIs, LLMs, or databases unless explicitly marked as integration tests.

## Documentation Standards

- README stays short and links to focused docs.
- API, DB, and RAG/LLM contracts belong in `docs/contracts`.
- Phase plans, progress, and verification records belong in `docs/phases/<phase>`.
- Security rules belong in `docs/security.md`.
- Architecture and module ownership belong in `docs/architecture.md`.
- Development commands and phase notes belong in `docs/development.md`.
- Durable decisions belong in `docs/decisions.md`.
- Operational fixes belong in `docs/troubleshooting.md`.
