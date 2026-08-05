from enum import StrEnum

from pydantic import BaseModel, ConfigDict


class StrictSchema(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class EvaluationStatus(StrEnum):
    LIKELY_ELIGIBLE = "LIKELY_ELIGIBLE"
    NEEDS_CONFIRMATION = "NEEDS_CONFIRMATION"
    AVAILABLE_LATER = "AVAILABLE_LATER"
    LIKELY_INELIGIBLE = "LIKELY_INELIGIBLE"
    OFFICIAL_CONFIRMATION_REQUIRED = "OFFICIAL_CONFIRMATION_REQUIRED"
