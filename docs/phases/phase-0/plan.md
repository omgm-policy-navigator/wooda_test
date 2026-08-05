# Phase 0 Plan

## Goal

Finalize the backend system architecture and data schema baseline so MVP implementation can start from stable contracts.

## Scope

- Establish FastAPI-centered service architecture.
- Fix the ERD baseline for 7 core DB tables and `policy_document`.
- Define REST API contract baseline.
- Define RAG prompt processing and Local LLM pipeline interface baseline.

## Out of Scope

- SQLAlchemy model implementation.
- Alembic migration implementation.
- PostgreSQL container orchestration.
- RAG retrieval implementation.
- Local LLM runtime implementation.
- Frontend React implementation.

## Completion Criteria

- DB ERD baseline is documented.
- REST API contract baseline is documented.
- System architecture baseline is documented.
- RAG and Local LLM interface contract is documented.
- Verification results are recorded in `verification.md`.
