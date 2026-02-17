"""Tests for configuration settings."""

import pytest
from pydantic import ValidationError

from voice_bot_tester.config import Settings


def test_settings_loads_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TWILIO_ACCOUNT_SID", "AC123")
    monkeypatch.setenv("TWILIO_AUTH_TOKEN", "token")
    monkeypatch.setenv("TWILIO_PHONE_NUMBER", "+15551234567")
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("LLM_API_ENDPOINT", "https://api.example.com/v1")
    monkeypatch.setenv("LLM_API_KEY", "key")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("LLM_API_FORMAT", "openai")
    monkeypatch.setenv("LLM_TIMEOUT", "20")
    monkeypatch.setenv("LLM_MAX_RETRIES", "2")
    monkeypatch.setenv("TRANSCRIPTION_SERVICE", "twilio")

    settings = Settings()

    assert settings.twilio_account_sid == "AC123"
    assert settings.twilio_auth_token.get_secret_value() == "token"
    assert settings.twilio_phone_number == "+15551234567"
    assert settings.llm_provider == "openai"
    assert str(settings.llm_api_endpoint) == "https://api.example.com/v1"
    assert settings.llm_api_key.get_secret_value() == "key"
    assert settings.llm_model == "test-model"
    assert settings.llm_api_format == "openai"
    assert settings.llm_timeout == 20
    assert settings.llm_max_retries == 2


def test_settings_requires_twilio_credentials(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_API_ENDPOINT", "https://api.example.com/v1")
    monkeypatch.setenv("LLM_API_KEY", "key")
    monkeypatch.setenv("LLM_MODEL", "test-model")

    with pytest.raises(ValidationError):
        Settings()
