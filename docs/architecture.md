# Architecture

This repository owns the MVP backend for a Seoul newlywed policy navigator. The frontend, policy ingestion workers, PostgreSQL, pgvector, and local LLM runtime are external boundaries until their implementations are added.

For the full product architecture plan, see [System Architecture](system-architecture.md).

## Runtime Stack

- Python 3.12
- FastAPI HTTP API
- Pydantic settings loaded from environment variables and optional `.env`
- Pytest for the initial test suite
- Future persistence target: PostgreSQL with pgvector

## Module Boundaries

- `src/backend`: FastAPI backend service and Python package.
- `src/frontend`: future React/Vite frontend boundary.
- `src/infra`: future infrastructure, Docker, database, and deployment boundary.
- `src/ai-engine`: future local LLM, embedding, and RAG runtime boundary.

- `src/backend/policy_navigator/api`: HTTP routes and request/response boundaries.
- `src/backend/policy_navigator/core`: cross-cutting runtime concerns such as settings and structured log formatting.
- `src/backend/policy_navigator/domain`: policy navigation concepts such as categories, rules, evaluations, and relation types.
- `src/backend/policy_navigator/services`: application use cases that coordinate domain logic and infrastructure adapters.
- `src/backend/policy_navigator/resources`: small development seed data only. It must not become the long-term policy data store.
- `tests`: executable tests mirroring user-visible API behavior and domain rules.

Environment examples live at repository root and inside each runtime boundary. Real `.env` files, virtual environments, caches, build outputs, logs, local data, and `node_modules` must stay untracked.

## Data Ownership

The backend owns normalized policy, question, user fact, evaluation, relation, and policy document records. RAG source documents remain attached to `policy_document` and should cite `source_url` and verification dates. Policy collection and administrator verification are separate ingestion responsibilities and should write through explicit adapters rather than route handlers.

## MVP Data Model

The first persistent schema should cover `category`, `policy`, `policy_rule`, `question`, `user_fact`, `policy_evaluation`, `policy_relation`, and `policy_document`. `policy_document.embedding` should use pgvector when PostgreSQL is introduced.

## Phase 0 Baseline Documents

- REST API contract: [API Contract](contracts/api.md)
- Database contract: [Database Contract](contracts/database.md)
- RAG and LLM contract: [RAG and LLM Contract](contracts/rag-llm.md)
- Security baseline: [Security](security.md)
- Phase record: [Phase 0 Plan](phases/phase-0/plan.md)

## Phase 1 Runtime Roots

- `src/backend/pyproject.toml`: split-ready FastAPI backend-service package metadata.
- `src/backend/requirements.txt`: backend-service runtime dependencies.
- `src/backend/requirements-dev.txt`: backend-service development dependencies.
- `src/ai-engine/pyproject.toml`: split-ready AI engine package metadata.
- `src/ai-engine/requirements.txt`: ai-engine runtime dependencies.
- `src/ai-engine/requirements-dev.txt`: ai-engine development dependencies.

## Dependency Isolation

- `src/backend` declares API-service dependencies only: FastAPI, Uvicorn, SQLAlchemy, Alembic, and Pydantic settings.
- `src/ai-engine` declares AI-engine runtime dependencies only and must not depend on FastAPI or Uvicorn.
- Heavy AI packages such as `torch`, `sentence-transformers`, and `transformers` must not be added to backend-service dependencies.
