"""Health check API routes."""

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.database.session import get_db
from app.repositories.health_repository import HealthRepository
from app.schemas.health import HealthResponse
from app.services.health_service import HealthService

router = APIRouter(tags=["health"])


def get_health_service(
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> HealthService:
    """Dependency factory wiring HealthRepository into HealthService."""
    return HealthService(settings=settings, health_repo=HealthRepository(db))


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Check API and PostgreSQL health",
)
def read_health(
    response: Response,
    service: HealthService = Depends(get_health_service),
) -> HealthResponse:
    """Return service and database readiness status."""
    health = service.get_health()
    if health.status != "ok":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return health
