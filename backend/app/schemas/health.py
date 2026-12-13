"""Health check response schemas."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class DatabaseHealth(BaseModel):
    """Database connectivity status."""

    status: Literal["connected", "error"]
    latency_ms: float | None = None
    detail: str | None = None


class HealthResponse(BaseModel):
    """Service and database health check payload."""

    status: Literal["ok", "degraded"]
    app_name: str
    environment: str
    version: str
    database: DatabaseHealth
    timestamp_utc: datetime
