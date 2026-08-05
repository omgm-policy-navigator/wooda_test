from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from policy_navigator.app.factory import create_app

ROOT = Path(__file__).resolve().parents[1]


def test_create_app_factory_returns_runnable_fastapi_instance() -> None:
    app = create_app()
    client = TestClient(app)

    assert isinstance(app, FastAPI)
    assert client.get("/api/v1/health").status_code == 200


def test_main_module_stays_lightweight() -> None:
    main_source = (ROOT / "src/backend/policy_navigator/main.py").read_text(encoding="utf-8")

    assert "create_app" in main_source
    assert "FastAPI(" not in main_source
    assert "include_router" not in main_source
    assert "DATABASE_URL" not in main_source
