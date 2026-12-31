import structlog
from fastapi import FastAPI

from rag.api.routes import health
from rag.config import settings

structlog.configure(
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer(),
    ],
)
log = structlog.get_logger()

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(health.router)


@app.on_event("startup")
async def startup() -> None:
    log.info("api_startup", app=settings.app_name, env=settings.environment)


@app.on_event("shutdown")
async def shutdown() -> None:
    log.info("api_shutdown")
