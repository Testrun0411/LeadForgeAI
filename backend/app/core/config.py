from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_name: str = "LeadForgeAI"
    app_env: str = "development"
    database_url: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
