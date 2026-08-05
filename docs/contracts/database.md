# Database Contract Baseline

Status: Fixed for Phase 0 planning baseline. SQLAlchemy models and Alembic migrations are not implemented in Phase 0.

## Storage

- Operational database: PostgreSQL
- Vector extension: pgvector
- Required bootstrap statement: `CREATE EXTENSION IF NOT EXISTS vector;`
- Bootstrap script: `src/infra/postgres/init/001-enable-pgvector.sql`
- Phase 0 DDL draft: `src/infra/postgres/ddl/phase-0-schema.sql`
- Embedding model baseline: `bge-m3`
- Embedding dimension baseline: `1024`
- SQLAlchemy type baseline for future model: `Vector(1024)`
- PostgreSQL DDL baseline for future migration: `embedding vector(1024)`

## Core Tables

### `category`

```text
id BIGSERIAL PRIMARY KEY
code TEXT NOT NULL UNIQUE
name TEXT NOT NULL
description TEXT NOT NULL
display_order INTEGER NOT NULL
```

### `policy`

```text
id BIGSERIAL PRIMARY KEY
category_id BIGINT NOT NULL REFERENCES category(id) ON DELETE RESTRICT
name TEXT NOT NULL
summary TEXT NOT NULL
managing_agency TEXT NOT NULL
application_url TEXT
application_start_date DATE
application_end_date DATE
status TEXT NOT NULL
source_url TEXT NOT NULL
verified_at TIMESTAMPTZ NOT NULL
```

### `policy_rule`

```text
id BIGSERIAL PRIMARY KEY
policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE
condition_key TEXT NOT NULL
operator TEXT NOT NULL
expected_value TEXT NOT NULL
required BOOLEAN NOT NULL DEFAULT TRUE
question_id BIGINT REFERENCES question(id) ON DELETE SET NULL
source_text TEXT NOT NULL
```

### `question`

```text
id BIGSERIAL PRIMARY KEY
category_id BIGINT NOT NULL REFERENCES category(id) ON DELETE CASCADE
condition_key TEXT NOT NULL
question_text TEXT NOT NULL
answer_type TEXT NOT NULL
options JSONB
priority INTEGER NOT NULL
parent_question_id BIGINT REFERENCES question(id) ON DELETE SET NULL
show_condition JSONB
```

### `user_fact`

```text
id BIGSERIAL PRIMARY KEY
condition_key TEXT NOT NULL
value JSONB
source TEXT NOT NULL
updated_at TIMESTAMPTZ NOT NULL
```

### `policy_evaluation`

```text
id BIGSERIAL PRIMARY KEY
policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE
result_status TEXT NOT NULL
matched_conditions JSONB NOT NULL
missing_conditions JSONB NOT NULL
failed_conditions JSONB NOT NULL
recommendation_score DOUBLE PRECISION
evaluated_at TIMESTAMPTZ NOT NULL
```

### `policy_relation`

```text
id BIGSERIAL PRIMARY KEY
from_policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE
to_policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE
relation_type TEXT NOT NULL
description TEXT NOT NULL
```

## RAG Table

### `policy_document`

```text
id BIGSERIAL PRIMARY KEY
policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE
document_type TEXT NOT NULL
title TEXT NOT NULL
content TEXT NOT NULL
source_url TEXT NOT NULL
embedding vector(1024)
```

## Deletion Policy

- `category -> policy`: `ON DELETE RESTRICT` to avoid accidental removal of active policies.
- `category -> question`: `ON DELETE CASCADE` because questions belong to a category.
- `policy -> policy_rule`: `ON DELETE CASCADE`.
- `policy -> policy_evaluation`: `ON DELETE CASCADE`.
- `policy -> policy_relation`: `ON DELETE CASCADE` for both `from_policy_id` and `to_policy_id`.
- `policy -> policy_document`: `ON DELETE CASCADE`.
- `question -> policy_rule`: `ON DELETE SET NULL` to preserve policy rules when question wording changes.
- `question -> question`: `ON DELETE SET NULL` for parent conditional questions.

## Ownership Rules

- `policy_document` owns official source text and embeddings.
- `user_fact` owns structured user answers.
- `policy_evaluation` owns reproducible recommendation results.
- `policy_relation` owns policy ordering, alternatives, conflicts, and reevaluation relations.
- Administrator-verified policy data is the only data eligible for production rule evaluation.
