"""Project-specific exceptions."""


class CallManagerError(RuntimeError):
    """Raised when call management fails."""


class WebhookValidationError(RuntimeError):
    """Raised when webhook validation fails."""
