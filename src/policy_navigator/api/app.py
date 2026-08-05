from fastapi import FastAPI

from policy_navigator.api.routes import health, policies
from policy_navigator.core.config import get_settings
from policy_navigator.core.logging import configure_logging


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    app.include_router(health.router, prefix=settings.api_prefix)
    app.include_router(policies.router, prefix=settings.api_prefix)
    return app
