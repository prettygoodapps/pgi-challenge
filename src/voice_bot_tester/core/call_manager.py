"""Twilio call lifecycle management."""

from dataclasses import dataclass

from twilio.base.exceptions import TwilioRestException
from twilio.rest import Client

from voice_bot_tester.config import Settings
from voice_bot_tester.utils import CallManagerError


@dataclass(frozen=True)
class CallSession:
    """Represents an active call session."""

    call_sid: str
    to_number: str
    from_number: str
    status: str


@dataclass(frozen=True)
class CallStatus:
    """Represents a call status snapshot."""

    call_sid: str
    status: str


class CallManager:
    """Manages Twilio call lifecycle operations."""

    def __init__(self, settings: Settings, client: Client | None = None) -> None:
        self._settings = settings
        self._client = client or Client(
            settings.twilio_account_sid,
            settings.twilio_auth_token.get_secret_value(),
        )

    def initiate_call(self, to_number: str, twiml_url: str) -> CallSession:
        """Initiate an outbound call to the target number."""
        if not twiml_url:
            raise CallManagerError("twiml_url is required to initiate a call")
        try:
            call = self._client.calls.create(
                to=to_number,
                from_=self._settings.twilio_phone_number,
                url=twiml_url,
            )
        except TwilioRestException as exc:
            raise CallManagerError("Failed to initiate call") from exc

        return CallSession(
            call_sid=call.sid,
            to_number=to_number,
            from_number=self._settings.twilio_phone_number,
            status=str(call.status),
        )

    def monitor_call(self, call_sid: str) -> CallStatus:
        """Fetch the current status of a call."""
        try:
            call = self._client.calls(call_sid).fetch()
        except TwilioRestException as exc:
            raise CallManagerError("Failed to fetch call status") from exc

        return CallStatus(call_sid=call.sid, status=str(call.status))

    def terminate_call(self, call_sid: str) -> CallStatus:
        """Terminate an active call."""
        try:
            call = self._client.calls(call_sid).update(status="completed")
        except TwilioRestException as exc:
            raise CallManagerError("Failed to terminate call") from exc

        return CallStatus(call_sid=call.sid, status=str(call.status))
