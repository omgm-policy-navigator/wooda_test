from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_frontend_api_base_url_uses_vite_environment_contract() -> None:
    env_types = (ROOT / "src/frontend/src/env.d.ts").read_text(encoding="utf-8")
    readme = (ROOT / "src/frontend/README.md").read_text(encoding="utf-8")

    assert "VITE_API_BASE_URL" in env_types
    assert "import.meta.env.VITE_API_BASE_URL" in readme
    assert (ROOT / "src/frontend/.env.development.example").exists()
    assert (ROOT / "src/frontend/.env.production.example").exists()
