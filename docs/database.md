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