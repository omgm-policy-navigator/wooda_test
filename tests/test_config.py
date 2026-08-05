from policy_navigator.core.config import Settings


def test_settings_include_external_service_boundaries() -> None:
    settings = Settings()

    assert settings.database_url.startswith("postgresql+psycopg://")
    assert settings.local_llm_url == "http://localhost:11434"