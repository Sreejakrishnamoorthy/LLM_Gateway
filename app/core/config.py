# lru_cache stands for Least Recently Used Cache.
# It stores the result of a function so that subsequent calls
# with the same arguments can reuse the result
# instead of executing the function again.
from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Application configuration
    app_name: str = "LLM_Gateway"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False

    # Gateway configuration
    default_provider: Literal["openai"] = "openai"

    # OpenAI configuration
    openai_api_key: SecretStr | None = None
    openai_base_url: str = "https://api.openai.com/v1"
    openai_default_model: str = "gpt-4o-mini"

    # Request configuration
    request_timeout: float = Field(default=30.0, gt=0)
    max_retries: int = Field(default=2, ge=0, le=5)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
