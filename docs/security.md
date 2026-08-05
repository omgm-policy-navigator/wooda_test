# Security Baseline

## Secret Management

- Real `.env` files must never be committed.
- Runtime examples may be committed only as `.env.example` or `.env.*.example` files.
- Virtual environments, caches, build outputs, logs, local data, and `node_modules` must stay untracked.

## Data Handling

- Do not send raw financial source transactions to Qwen3 4B or other local LLM runtimes.
- Use sanitized summaries or derived signals for LLM-facing prompts.
- Missing values must remain nullable or explicitly unknown. They must not be interpreted as `false` or `0`.
- Nullable signals must be excluded from calculations and coverage must be adjusted.

## API and DB Contracts

- Persistence entities and API response schemas must remain separate.
- API, analysis, and DB contract changes must update `docs/contracts` in the same PR.
- Policy recommendations must preserve official confirmation requirements.

## Current Phase 0 State

- No authentication, payment, sensitive identity verification, SQLAlchemy model, or Alembic migration is implemented.
- The only executable backend endpoints are health and category listing.

## Merge Review Checks

- `.gitignore` blocks `.env`, `.env.*`, `.venv/`, `**/__pycache__/`, `*.pyc`, `.pytest_cache/`, `node_modules/`, logs, build outputs, and local data.
- `.env.example` files are allowed for repository root, backend, and ai-engine runtime boundaries.
- Frontend Vite environment examples use `.env.development.example` and `.env.production.example`.
