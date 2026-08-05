from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class AIEngineSettings(BaseSettings):
    ai_engine_env: str = "local"
    local_llm_url: str = "http://localhost:11434"
    embedding_model: str = "bge-m3"
    vector_database_url: str = "postgresql+psycopg://wooda:wooda@localhost:5432/wooda_policy"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_ai_engine_settings() -> AIEngineSettings:
    return AIEngineSettings()