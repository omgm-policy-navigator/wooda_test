from fastapi.testclient import TestClient

from policy_navigator.app.factory import create_app


def test_categories_are_ordered_mvp_policy_fields() -> None:
    client = TestClient(create_app())

    response = client.get("/api/v1/categories")

    assert response.status_code == 200
    payload = response.json()
    assert [item["code"] for item in payload] == [
        "HOUSING",
        "LOAN",
        "WEDDING",
        "TAX",
        "CHILDCARE",
    ]
