from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

from pydantic import BaseModel, Field, computed_field


_BACKEND_ROOT = Path(__file__).resolve().parent.parent.parent
_DEFAULT_STORAGE_DIR = _BACKEND_ROOT / "storage" / "files"


def _required_env(key: str) -> str:
    value = os.environ.get(key)
    if value is None or value == "":
        raise RuntimeError(f"Required environment variable is missing: {key}")
    return value


def _int_env(key: str, default: int) -> int:
    raw = os.environ.get(key)
    if raw is None or raw == "":
        return default
    return int(raw)


class Settings(BaseModel):
    """Strongly-typed application settings, validated at startup.

    Required values raise ``RuntimeError`` immediately if absent, so the
    process never starts with an undefined connection string.
    """

    model_config = {"frozen": True}

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str
    PGPORT: int = 5432

    REDIS_URL: str = "redis://backend-redis:6379/0"

    STORAGE_DIR: Path = _DEFAULT_STORAGE_DIR
    MAX_UPLOAD_BYTES: int = Field(default=50 * 1024 * 1024, ge=1)
    UPLOAD_CHUNK_BYTES: int = Field(default=1 * 1024 * 1024, ge=1)

    SUSPICIOUS_SIZE_BYTES: int = Field(default=10 * 1024 * 1024, ge=1)
    SUSPICIOUS_EXTENSIONS: tuple[str, ...] = (".exe", ".bat", ".cmd", ".sh", ".js")

    CORS_ORIGINS: tuple[str, ...] = (
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    )

    @computed_field
    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.PGPORT}/{self.POSTGRES_DB}"
        )

    @classmethod
    def load(cls) -> "Settings":
        return cls(
            POSTGRES_USER=_required_env("POSTGRES_USER"),
            POSTGRES_PASSWORD=_required_env("POSTGRES_PASSWORD"),
            POSTGRES_DB=_required_env("POSTGRES_DB"),
            POSTGRES_HOST=_required_env("POSTGRES_HOST"),
            PGPORT=_int_env("PGPORT", 5432),
            REDIS_URL=os.environ.get("REDIS_URL")
            or os.environ.get("CELERY_BROKER_URL")
            or "redis://backend-redis:6379/0",
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings.load()
