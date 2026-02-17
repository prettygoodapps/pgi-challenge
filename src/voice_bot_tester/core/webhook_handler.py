"""Twilio webhook validation and parsing."""

from dataclasses import dataclass
from typing import Mapping

from twilio.request_validator import RequestValidator

from voice_bot_tester.config import Settings
from voice_bot_tester.utils import WebhookValidationError


@dataclass(frozen=True)
class TwilioEvent:
    """Represents a parsed Twilio webhook event."""

    event_type: str
    call_sid: str
    payload: dict[str, str]


class WebhookHandler:
    """Validates and parses incoming Twilio webhooks."""

    def __init__(self, settings: Settings, validator: RequestValidator | None = None) -> None:
        self._validator = validator or RequestValidator(
            settings.twilio_auth_token.get_secret_value()
        )

    def validate_request(self, url: str, params: Mapping[str, str], signature: str) -> bool:
        """Validate a Twilio webhook signature."""
        return self._validator.validate(url, params, signature)

    def handle_event(self, params: Mapping[str, str]) -> TwilioEvent:
        """Parse a Twilio webhook payload into a TwilioEvent."""
        call_sid = params.get("CallSid", "")
        if not call_sid:
            raise WebhookValidationError("Missing CallSid in webhook payload")

        event_type = params.get("CallStatus", "unknown")
        return TwilioEvent(event_type=event_type, call_sid=call_sid, payload=dict(params))
