# Architecture Decisions

Record durable decisions here once they change implementation direction or constrain future work.

## ADR Format

- Date
- Status: Proposed, Accepted, Superseded
- Context
- Decision
- Consequences

## 2026-08-05: Backend-first FastAPI Skeleton

Status: Accepted

Context: The provided MVP architecture names React, FastAPI, PostgreSQL, pgvector, local LLM, and a policy data collection pipeline. The current repository is empty except for README, so the safest first ownership boundary is the backend service.

Decision: Initialize a Python 3.12 FastAPI backend with explicit API, core, domain, service, and resource modules. Keep database, RAG, and ingestion as documented next-phase boundaries rather than placeholder implementations.

Consequences: The service can run and expose health/category endpoints immediately. Future DB and RAG work should replace seed resources through adapters without changing route ownership.
