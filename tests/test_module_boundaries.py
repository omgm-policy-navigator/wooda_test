from ai_engine.core.config import get_ai_engine_settings
from policy_navigator.app.factory import create_app


def test_backend_and_ai_engine_module_boundaries_are_importable() -> None:
    app = create_app()
    ai_settings = get_ai_engine_settings()

    assert app.title == "OMGM Policy Navigator"
    assert ai_settings.embedding_model == "bge-m3"
