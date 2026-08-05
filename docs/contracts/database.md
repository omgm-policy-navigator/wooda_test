# Database Contract Baseline

Status: Fixed for Phase 0 planning baseline. SQLAlchemy models and Alembic migrations are not implemented in Phase 0.

## Storage

- Operational database: PostgreSQL
- Vector extension: pgvector
- Required bootstrap statement: `CREATE EXTENSION IF NOT EXISTS vector;`
- Bootstrap script: `src/infra/postgres/init/001-enable-pgvector.sql`

## Core Tables

### `category`

```text
id
code
name
description
display_order
```

### `policy`

```text
id
category_id
name
summary
managing_agency
application_url
application_start_date
application_end_date
status
source_url
verified_at
```

### `policy_rule`

```text
id
policy_id
condition_key
operator
expected_value
required
question_id
source_text
```

### `question`

```text
id
category_id
condition_key
question_text
answer_type
options
priority
parent_question_id
show_condition
```

### `user_fact`

```text
id
condition_key
value
source
updated_at
```

### `policy_evaluation`

```text
id
policy_id
result_status
matched_conditions
missing_conditions
failed_conditions
recommendation_score
evaluated_at
```

### `policy_relation`

```text
id
from_policy_id
to_policy_id
relation_type
description
```

## RAG Table

### `policy_document`

```text
id
policy_id
document_type
title
content
source_url
embedding
```

`embedding` requires pgvector after migrations are introduced.

## Ownership Rules

- `policy_document` owns official source text and embeddings.
- `user_fact` owns structured user answers.
- `policy_evaluation` owns reproducible recommendation results.
- `policy_relation` owns policy ordering, alternatives, conflicts, and reevaluation relations.
- Administrator-verified policy data is the only data eligible for production rule evaluation.
