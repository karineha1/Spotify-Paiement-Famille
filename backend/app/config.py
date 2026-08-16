from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        case_sensitive=False,
        extra='ignore',
    )

    app_name: str = 'spotify-family-payments'
    environment: Literal['development', 'production'] = 'development'
    database_url: str = 'sqlite:///./spotify_family.db'
    frontend_url: str = 'http://localhost:5173'
    default_coverage_months: int = 6
    resend_api_key: str | None = None
    resend_from_email: str | None = None
    reminder_days_before_expiry: int = 7


@lru_cache
def get_settings() -> Settings:
    return Settings()
