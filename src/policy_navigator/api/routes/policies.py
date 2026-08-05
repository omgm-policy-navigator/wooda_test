from fastapi import APIRouter

from policy_navigator.services.category_service import list_categories

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("")
def get_categories() -> list[dict[str, str | int]]:
    return [category.model_dump() for category in list_categories()]
