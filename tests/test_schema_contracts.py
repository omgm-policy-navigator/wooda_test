from pydantic import ValidationError

from policy_navigator.schemas.diagnosis import DiagnosisRequest, DiagnosisResponse
from policy_navigator.schemas.graph import GraphDataResponse
from policy_navigator.schemas.policy import CategoryResponse


def test_api_schemas_are_strict_and_separate_from_domain_entities() -> None:
    category = CategoryResponse(
        id=1,
        code="HOUSING",
        name="주거",
        description="임차보증금, 공공임대 등 주거 정책",
        display_order=1,
    )

    assert category.code == "HOUSING"

    try:
        CategoryResponse(
            id=1,
            code="HOUSING",
            name="주거",
            description="임차보증금, 공공임대 등 주거 정책",
            display_order=1,
            unexpected="field",
        )
    except ValidationError:
        pass
    else:
        raise AssertionError("Strict response schema accepted an unexpected field")


def test_phase_0_dto_contracts_are_importable() -> None:
    diagnosis = DiagnosisRequest(category_code="HOUSING", user_facts=[])
    response = DiagnosisResponse(
        evaluations=[],
        coverage=0.0,
        insufficient_data=True,
    )
    graph = GraphDataResponse(nodes=[], edges=[])

    assert diagnosis.category_code == "HOUSING"
    assert response.insufficient_data is True
    assert graph.nodes == []
