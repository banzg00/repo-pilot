from datetime import date
from functools import lru_cache
from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# src/repo_pilot/config.py -> parents[2] is the repo root
ROOT_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: str
    github_token: SecretStr
    target_repo: str = Field(pattern=r"^[\w.-]+/[\w.-]+$")
    test_split_date: date


@lru_cache
def get_settings() -> Settings:
    return Settings()
