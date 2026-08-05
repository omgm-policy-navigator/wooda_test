from datetime import date, datetime

from pydantic import AnyUrl

from policy_navigator.schemas.common import StrictSchema


class CategoryResponse(StrictSchema):
    id: int
    code: str
    name: str
    description: str
    display_order: int


class PolicyDetailResponse(StrictSchema):
    id: int
    category_id: int
    name: str
    summary: str
    managing_agency: str
    application_url: AnyUrl | None = None
    application_start_date: date | None = None
    application_end_date: date | None = None
    status: str
    source_url: AnyUrl
    verified_at: datetime
