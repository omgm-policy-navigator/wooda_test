from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AI_HEAVY_PACKAGES = {"torch", "sentence-transformers", "transformers", "accelerate"}
BACKEND_REQUIRED = {"fastapi", "uvicorn", "sqlalchemy", "alembic", "pydantic-settings"}


def _read_dependency_files(*relative_paths: str) -> str:
    return "\n".join((ROOT / path).read_text(encoding="utf-8") for path in relative_paths)


def test_backend_dependencies_are_api_service_only() -> None:
    dependency_text = _read_dependency_files(
        "src/backend/pyproject.toml",
        "src/backend/requirements.txt",
    ).lower()

    for package in BACKEND_REQUIRED:
        assert package in dependency_text

    for package in AI_HEAVY_PACKAGES:
        assert package not in dependency_text


def test_ai_engine_dependencies_do_not_include_fastapi_runtime() -> None:
    dependency_text = _read_dependency_files(
        "src/ai-engine/pyproject.toml",
        "src/ai-engine/requirements.txt",
    ).lower()

    assert "pydantic-settings" in dependency_text
    assert "fastapi" not in dependency_text
    assert "uvicorn" not in dependency_text
