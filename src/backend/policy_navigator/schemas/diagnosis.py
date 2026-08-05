from typing import Any

from pydantic import Field

from policy_navigator.schemas.common import EvaluationStatus, StrictSchema


class UserFactInput(StrictSchema):
    condition_key: str = Field(min_length=1)
    value: str | int | float | bool | None
    source: str = Field(default="USER")


class DiagnosisRequest(StrictSchema):
    category_code: str = Field(min_length=1)
    user_facts: list[UserFactInput]


class PolicyEvaluationItem(StrictSchema):
    policy_id: int
    result_status: EvaluationStatus
    matched_conditions: list[str]
    missing_conditions: list[str]
    failed_conditions: list[str]
    recommendation_score: float | None = None
    official_confirmation_required: bool = True


class DiagnosisResponse(StrictSchema):
    evaluations: list[PolicyEvaluationItem]
    coverage: float = Field(ge=0.0, le=1.0)
    insufficient_data: bool
    metadata: dict[str, Any] = Field(default_factory=dict)
