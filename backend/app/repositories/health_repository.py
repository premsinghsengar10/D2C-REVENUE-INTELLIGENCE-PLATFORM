"""Repository for verifying database connectivity."""

from dataclasses import dataclass
import logging
import time

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class DatabasePingResult:
    """Result of a lightweight database health check."""

    connected: bool
    latency_ms: float | None = None
    error_message: str | None = None


class HealthRepository:
    """Encapsulates database health queries."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def ping(self) -> DatabasePingResult:
        """Execute a lightweight SELECT 1 query against PostgreSQL."""
        start = time.perf_counter()
        try:
            self._db.execute(text("SELECT 1"))
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            return DatabasePingResult(connected=True, latency_ms=latency_ms)
        except SQLAlchemyError as exc:
            logger.warning("Database health check failed: %s", exc.__class__.__name__)
            return DatabasePingResult(
                connected=False,
                latency_ms=None,
                error_message="Database connection failed.",
            )
