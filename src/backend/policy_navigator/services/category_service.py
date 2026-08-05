from policy_navigator.domain.category import Category
from policy_navigator.resources.seed_categories import SEED_CATEGORIES


def list_categories() -> list[Category]:
    return [Category(**item) for item in sorted(SEED_CATEGORIES, key=lambda row: row["display_order"])]
