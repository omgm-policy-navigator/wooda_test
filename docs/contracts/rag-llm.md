# RAG and Local LLM Interface Baseline

Status: Fixed for Phase 0 planning baseline. Runtime implementation is deferred.

## Boundaries

- `src/ai-engine` owns the future local LLM, embedding, and RAG runtime boundary.
- Backend APIs must not send raw financial source transactions to Qwen3 4B or any local LLM.
- Rule-based policy evaluation is authoritative for eligibility status. LLM output supports explanation only.

## Inputs

RAG explanation requests may receive:

- policy id or policy node id
- question text
- selected graph node context
- sanitized user condition summary
- retrieved official policy document chunks

## Outputs

LLM-assisted answers must include:

- answer text
- cited policy document source URLs when available
- official confirmation warning when needed
- unknown or missing condition signals when data is insufficient

## Prohibited Behavior

- Do not invent eligibility results when rule coverage is insufficient.
- Do not treat absent data as `false` or `0`.
- Do not generate arbitrary persona, MBTI, or unrelated behavioral labels from insufficient evidence.
- Do not bypass official source citations for policy conditions, documents, deadlines, or application links.

## Interface Contracts

- `src/ai-engine/ai_engine/interfaces/llm.py` defines `BaseLLMService`.
- `src/ai-engine/ai_engine/interfaces/vector_store.py` defines `BaseVectorStore`.
- `BaseVectorStore.embedding_dimensions` is fixed to `1024` for the bge-m3 baseline.
