"""Tests for health endpoint and service layering."""

from fastapi import Response

from app.api.v1.health import read_health
from app.core.config import Settings
from app.main import app
from app.repositories.health_repository import DatabasePingResult
from app.services.health_service import HealthService


class StubHealthRepository:
    """In-memory stub simulating database ping results for unit tests."""

    def __init__(self, result: DatabasePingResult) -> None:
        self._result = result

    def ping(self) -> DatabasePingResult:
        return self._result


def test_health_routes_are_registered() -> None:
    paths = set(app.openapi()["paths"].keys())
    assert "/health" in paths
    assert "/api/v1/health" in paths


def test_health_endpoint_ok() -> None:
    stub_service = HealthService(
        settings=Settings(_env_file=None, app_env="test"),
        health_repo=StubHealthRepository(DatabasePingResult(connected=True, latency_ms=1.25)),  # type: ignore[arg-type]
    )
    response = Response()
    body = read_health(response=response, service=stub_service)
    assert response.status_code is None or response.status_code == 200
    assert body.status == "ok"
    assert body.database.status == "connected"
    assert body.database.latency_ms == 1.25
    assert body.environment == "test"


def test_health_endpoint_degraded_returns_503() -> None:
    stub_service = HealthService(
        settings=Settings(_env_file=None, app_env="test"),
        health_repo=StubHealthRepository(
            DatabasePingResult(connected=False, error_message="Database connection failed.")
        ),  # type: ignore[arg-type]
    )
    response = Response()
    body = read_health(response=response, service=stub_service)
    assert response.status_code == 503
    assert body.status == "degraded"
    assert body.database.status == "error"
    assert body.database.detail == "Database connection failed."
