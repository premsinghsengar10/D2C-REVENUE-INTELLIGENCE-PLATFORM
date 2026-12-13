"""Health check orchestration service."""

from datetime import datetime, timezone

from app.core.config import Settings
from app.repositories.health_repository import HealthRepository
from app.schemas.health import DatabaseHealth, HealthResponse


class HealthService:
    """Coordinates application metadata and database readiness checks."""

    def __init__(self, settings: Settings, health_repo: HealthRepository) -> None:
        self._settings = settings
        self._health_repo = health_repo

    def get_health(self) -> HealthResponse:
        """Return overall service health including database status."""
        ping = self._health_repo.ping()
        if ping.connected:
            db_health = DatabaseHealth(
                status="connected",
                latency_ms=ping.latency_ms,
                detail="PostgreSQL connection verified.",
            )
            overall_status = "ok"
        else:
            db_health = DatabaseHealth(
                status="error",
                latency_ms=None,
                detail=ping.error_message or "Database unavailable.",
            )
            overall_status = "degraded"

        return HealthResponse(
            status=overall_status,
            app_name=self._settings.app_name,
            environment=self._settings.app_env,
            version=self._settings.app_version,
            database=db_health,
            timestamp_utc=datetime.now(timezone.utc),
        )
