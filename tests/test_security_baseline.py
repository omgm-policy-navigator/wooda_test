from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_gitignore_blocks_secret_and_generated_files() -> None:
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")

    required_patterns = [
        ".env",
        ".venv/",
        "**/__pycache__/",
        "*.pyc",
        ".pytest_cache/",
        "node_modules/",
    ]

    for pattern in required_patterns:
        assert pattern in gitignore


def test_environment_examples_are_documented_for_runtime_boundaries() -> None:
    expected_files = [
        ROOT / ".env.example",
        ROOT / "src/backend/.env.example",
        ROOT / "src/ai-engine/.env.example",
        ROOT / "src/frontend/.env.development.example",
        ROOT / "src/frontend/.env.production.example",
    ]

    for path in expected_files:
        assert path.exists(), f"Missing environment example: {path}"

    backend_example = (ROOT / "src/backend/.env.example").read_text(encoding="utf-8")
    frontend_example = (ROOT / "src/frontend/.env.development.example").read_text(encoding="utf-8")

    assert "DATABASE_URL=" in backend_example
    assert "LOCAL_LLM_URL=" in backend_example
    assert "VITE_API_BASE_URL=" in frontend_example


def test_pgvector_bootstrap_script_is_defined_before_migrations() -> None:
    script = ROOT / "src/infra/postgres/init/001-enable-pgvector.sql"

    assert script.exists()
    assert "CREATE EXTENSION IF NOT EXISTS vector;" in script.read_text(encoding="utf-8")
