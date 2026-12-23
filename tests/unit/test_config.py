# unit test file for config.py
import pytest
from pydantic import ValidationError

from app.core.config import Settings, get_settings


@pytest.fixture(autouse=True)
def isolate_environment(monkeypatch):
    for field in Settings.model_fields:
        monkeypatch.delenv(field.upper(), raising=False)
        monkeypatch.delenv(field.lower(), raising=False)


def test_default_settings():
    settings = Settings(_env_file=None)

    assert settings.app_name == "LLM_Gateway"
    assert settings.app_version == "0.1.0"
    assert settings.environment == "development"
    assert settings.debug is False


def test_default_provider():
    settings = Settings(_env_file=None)

    assert settings.default_provider == "openai"


def test_default_openai_model():
    settings = Settings(_env_file=None)

    assert settings.openai_default_model == "gpt-4o-mini"


def test_invalid_provider():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, default_provider="invalid")


def test_invalid_timeout():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, request_timeout=0)


def test_invalid_retries():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, max_retries=6)


def test_api_key_is_masked():
    settings = Settings(_env_file=None, openai_api_key="test-secret-key")

    assert settings.openai_api_key is not None
    assert "test-secret-key" not in str(settings.openai_api_key)

    assert settings.openai_api_key.get_secret_value() == "test-secret-key"


def test_environment_override(monkeypatch):
    monkeypatch.setenv("ENVIRONMENT", "production")

    settings = Settings(_env_file=None)

    assert settings.environment == "production"


def test_settings_cache():
    assert get_settings() is get_settings()
