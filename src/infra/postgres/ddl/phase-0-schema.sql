-- Phase 0 database contract DDL draft. This is not an Alembic migration.
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE category (
    id BIGSERIAL PRIMARY KEY,
    code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    description TEXT NOT NULL,
    display_order INTEGER NOT NULL
);

CREATE TABLE policy (
    id BIGSERIAL PRIMARY KEY,
    category_id BIGINT NOT NULL REFERENCES category(id) ON DELETE RESTRICT,
    name TEXT NOT NULL,
    summary TEXT NOT NULL,
    managing_agency TEXT NOT NULL,
    application_url TEXT,
    application_start_date DATE,
    application_end_date DATE,
    status TEXT NOT NULL,
    source_url TEXT NOT NULL,
    verified_at TIMESTAMPTZ NOT NULL
);

CREATE TABLE policy_rule (
    id BIGSERIAL PRIMARY KEY,
    policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE,
    condition_key TEXT NOT NULL,
    operator TEXT NOT NULL,
    expected_value TEXT NOT NULL,
    required BOOLEAN NOT NULL DEFAULT TRUE,
    question_id BIGINT,
    source_text TEXT NOT NULL
);

CREATE TABLE question (
    id BIGSERIAL PRIMARY KEY,
    category_id BIGINT NOT NULL REFERENCES category(id) ON DELETE CASCADE,
    condition_key TEXT NOT NULL,
    question_text TEXT NOT NULL,
    answer_type TEXT NOT NULL,
    options JSONB,
    priority INTEGER NOT NULL,
    parent_question_id BIGINT REFERENCES question(id) ON DELETE SET NULL,
    show_condition JSONB
);

ALTER TABLE policy_rule
    ADD CONSTRAINT fk_policy_rule_question
    FOREIGN KEY (question_id) REFERENCES question(id) ON DELETE SET NULL;

CREATE TABLE user_fact (
    id BIGSERIAL PRIMARY KEY,
    condition_key TEXT NOT NULL,
    value JSONB,
    source TEXT NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL
);

CREATE TABLE policy_evaluation (
    id BIGSERIAL PRIMARY KEY,
    policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE,
    result_status TEXT NOT NULL,
    matched_conditions JSONB NOT NULL,
    missing_conditions JSONB NOT NULL,
    failed_conditions JSONB NOT NULL,
    recommendation_score DOUBLE PRECISION,
    evaluated_at TIMESTAMPTZ NOT NULL
);

CREATE TABLE policy_relation (
    id BIGSERIAL PRIMARY KEY,
    from_policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE,
    to_policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE,
    relation_type TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE policy_document (
    id BIGSERIAL PRIMARY KEY,
    policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE,
    document_type TEXT NOT NULL,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    source_url TEXT NOT NULL,
    embedding vector(1024)
);
