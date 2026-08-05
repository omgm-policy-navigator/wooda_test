from policy_navigator.domain.category import Category
from policy_navigator.resources.seed_categories import SEED_CATEGORIES


def list_categories() -> list[Category]:
    ordered_categories = sorted(SEED_CATEGORIES, key=lambda row: row["display_order"])
    return [Category(**item) for item in ordered_categories]
