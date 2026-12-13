"""Tests for application configuration."""

from app.core.config import Settings


def test_default_database_url_construction() -> None:
    settings = Settings(
        _env_file=None,
        postgres_host="db.local",
        postgres_port=5433,
        postgres_db="intel",
        postgres_user="appuser",
        postgres_password="secret",
        database_url=None,
    )
    assert settings.effective_database_url == "postgresql+psycopg://appuser:secret@db.local:5433/intel"


def test_cors_origins_csv_parsing() -> None:
    settings = Settings(
        _env_file=None,
        backend_cors_origins="http://localhost:5173, https://example.test",
    )
    assert settings.backend_cors_origins == ["http://localhost:5173", "https://example.test"]
