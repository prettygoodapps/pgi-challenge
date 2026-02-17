"""Tests for Twilio call manager."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from voice_bot_tester.config import Settings
from voice_bot_tester.core.call_manager import CallManager
from voice_bot_tester.utils import CallManagerError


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


def test_initiate_call_success() -> None:
    settings = _build_settings()
    mock_client = MagicMock()
    mock_client.calls.create.return_value = SimpleNamespace(sid="CA123", status="queued")

    manager = CallManager(settings=settings, client=mock_client)
    session = manager.initiate_call(to_number="+15550001111", twiml_url="https://x.test")

    assert session.call_sid == "CA123"
    assert session.to_number == "+15550001111"
    assert session.from_number == settings.twilio_phone_number
    mock_client.calls.create.assert_called_once_with(
        to="+15550001111",
        from_=settings.twilio_phone_number,
        url="https://x.test",
    )


def test_initiate_call_requires_twiml_url() -> None:
    settings = _build_settings()
    manager = CallManager(settings=settings, client=MagicMock())

    with pytest.raises(CallManagerError):
        manager.initiate_call(to_number="+15550001111", twiml_url="")


def test_monitor_call_success() -> None:
    settings = _build_settings()
    mock_client = MagicMock()
    mock_client.calls.return_value.fetch.return_value = SimpleNamespace(
        sid="CA123", status="in-progress"
    )

    manager = CallManager(settings=settings, client=mock_client)
    status = manager.monitor_call(call_sid="CA123")

    assert status.call_sid == "CA123"
    assert status.status == "in-progress"
    mock_client.calls.assert_called_once_with("CA123")


def test_terminate_call_success() -> None:
    settings = _build_settings()
    mock_client = MagicMock()
    mock_client.calls.return_value.update.return_value = SimpleNamespace(
        sid="CA123", status="completed"
    )

    manager = CallManager(settings=settings, client=mock_client)
    status = manager.terminate_call(call_sid="CA123")

    assert status.call_sid == "CA123"
    assert status.status == "completed"
    mock_client.calls.assert_called_once_with("CA123")
