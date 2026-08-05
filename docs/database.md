# Database Setup

## Connection Settings

The backend reads database connection settings from environment variables through `policy_navigator.core.config.Settings`.

Required runtime variable for persistent storage phases:

```text
DATABASE_URL=postgresql+psycopg://wooda:wooda@localhost:5432/wooda_policy
```

Local LLM integration should use:

```text
LOCAL_LLM_URL=http://localhost:11434
```

## pgvector Extension

PostgreSQL must enable the `vector` extension before any migration creates vector columns or indexes.

The bootstrap SQL lives at:

```text
src/infra/postgres/init/001-enable-pgvector.sql
```

Migration tools such as Alembic must preserve this precondition:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

When Alembic is introduced, the first migration should either execute the same statement or document that the infra bootstrap script is mandatory before migrations run.

## Merge Review Checklist

- `CREATE EXTENSION IF NOT EXISTS vector;` is present in `src/infra/postgres/init/001-enable-pgvector.sql`.
- Future Alembic migrations that create `policy_document.embedding` must either run the same statement first or document that the infra bootstrap has already run.
- Phase 0 intentionally has no SQLAlchemy engine/session or Alembic environment, so the bootstrap script is the fixed precondition contract.

## Vector Dimension Baseline

- Embedding model: `bge-m3`.
- Vector dimension: `1024`.
- Future SQLAlchemy model type: `Vector(1024)`.
- Phase 0 DDL draft: `src/infra/postgres/ddl/phase-0-schema.sql`.
