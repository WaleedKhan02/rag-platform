from fastapi import APIRouter
from pydantic import BaseModel

from rag.config import settings

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str
    app: str
    environment: str


@router.get("/healthz", response_model=HealthResponse)
async def healthz() -> HealthResponse:
    """Liveness: process is up. Cheap, no dependencies."""
    return HealthResponse(status="ok", app=settings.app_name, environment=settings.environment)


@router.get("/readyz", response_model=HealthResponse)
async def readyz() -> HealthResponse:
    """Readiness: dependencies reachable. (Wired to Qdrant in Phase 1.)"""
    return HealthResponse(status="ok", app=settings.app_name, environment=settings.environment)
