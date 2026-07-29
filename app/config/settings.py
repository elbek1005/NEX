from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    bot_token: SecretStr
    bot_name: str = "NEX"
    environment: Literal["local", "development", "staging", "production"] = "local"
    database_url: str = "postgresql+asyncpg://nex:nex@localhost:5432/nex"
    redis_url: str = "redis://localhost:6379/0"
    log_level: str = "INFO"
    log_path: str = "logs/nex.log"

    @field_validator("database_url")
    @classmethod
    def database_url_uses_asyncpg(cls, value: str) -> str:
        if not value.startswith("postgresql+asyncpg://"):
            message = "DATABASE_URL must use the postgresql+asyncpg driver"
            raise ValueError(message)
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
