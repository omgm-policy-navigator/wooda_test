# REST API Contract Baseline

Status: Fixed for Phase 0 planning baseline.

## Principles

- API response schemas must be defined separately from persistence entities.
- Router handlers own HTTP translation only; application decisions belong in services or domain modules.
- Missing data must be represented explicitly and must not be collapsed into `false` or `0`.
- Official confirmation requirements must remain visible in policy-facing responses.
- Pydantic v2 strict DTO contracts live under `src/backend/policy_navigator/schemas`.

## Versioning

MVP endpoints use the `/api/v1` prefix.

## Implemented Endpoints

### `GET /api/v1/health`

Returns service health and runtime identity.

Response:

```json
{
  "status": "ok",
  "app": "OMGM Policy Navigator",
  "environment": "local"
}
```

### `GET /api/v1/categories`

Returns the fixed MVP policy categories in display order.

Response item:

```json
{
  "id": 1,
  "code": "HOUSING",
  "name": "주거",
  "description": "임차보증금, 공공임대 등 주거 정책",
  "display_order": 1
}
```

Category codes:

```text
HOUSING
LOAN
WEDDING
TAX
CHILDCARE
```

## DTO Baseline

The following DTOs are fixed as Phase 0 interface contracts but are not wired to production endpoints yet:

- `CategoryResponse`
- `PolicyDetailResponse`
- `DiagnosisRequest`
- `DiagnosisResponse`
- `GraphDataResponse`

## Planned API Surface

These endpoints are part of the Phase 0 contract baseline but are not implemented in Phase 0:

- `GET /api/v1/questions?category=...`
- `POST /api/v1/user-facts`
- `POST /api/v1/evaluations`
- `GET /api/v1/policy-graph`
- `GET /api/v1/policies/{id}`
- `POST /api/v1/chat`

Implementation phases must update this contract in the same PR as any API change.
