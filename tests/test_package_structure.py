import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND_PACKAGES = [
    "policy_navigator.app",
    "policy_navigator.api",
    "policy_navigator.core",
    "policy_navigator.models",
    "policy_navigator.schemas",
    "policy_navigator.services",
]
AI_ENGINE_PACKAGES = [
    "ai_engine.core",
    "ai_engine.interfaces",
    "ai_engine.models",
    "ai_engine.services",
]


def test_layered_backend_packages_have_init_files_and_import() -> None:
    for package in BACKEND_PACKAGES:
        relative = Path("src/backend") / Path(*package.split(".")) / "__init__.py"
        assert (ROOT / relative).exists()
        importlib.import_module(package)


def test_ai_engine_packages_have_init_files_and_import() -> None:
    for package in AI_ENGINE_PACKAGES:
        relative = Path("src/ai-engine") / Path(*package.split(".")) / "__init__.py"
        assert (ROOT / relative).exists()
        importlib.import_module(package)
