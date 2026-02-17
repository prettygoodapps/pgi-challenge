"""Tests for Twilio webhook handler."""

from unittest.mock import MagicMock

import pytest

from voice_bot_tester.config import Settings
from voice_bot_tester.core.webhook_handler import WebhookHandler
from voice_bot_tester.utils import WebhookValidationError


def _build_settings() -> Settings:
    return Settings(
        twilio_account_sid="AC123",
        twilio_auth_token="token",
        twilio_phone_number="+15551234567",
        llm_provider="openai",
        llm_api_endpoint="https://api.example.com/v1",
        llm_api_key="key",
        llm_model="test-model",
    )


def test_validate_request_uses_validator() -> None:
    settings = _build_settings()
    mock_validator = MagicMock()
    mock_validator.validate.return_value = True

    handler = WebhookHandler(settings=settings, validator=mock_validator)
    result = handler.validate_request("https://example.com", {"CallSid": "CA123"}, "sig")

    assert result is True
    mock_validator.validate.assert_called_once()


def test_handle_event_requires_call_sid() -> None:
    settings = _build_settings()
    handler = WebhookHandler(settings=settings, validator=MagicMock())

    with pytest.raises(WebhookValidationError):
        handler.handle_event({"CallStatus": "queued"})


def test_handle_event_parses_payload() -> None:
    settings = _build_settings()
    handler = WebhookHandler(settings=settings, validator=MagicMock())

    event = handler.handle_event({"CallSid": "CA123", "CallStatus": "ringing"})

    assert event.call_sid == "CA123"
    assert event.event_type == "ringing"
