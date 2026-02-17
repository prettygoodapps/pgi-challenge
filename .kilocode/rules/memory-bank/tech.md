# Technology Stack

## Core Technologies

- Python 3.11+
- UV for dependency management and tooling
- Twilio SDK for telephony integration
- httpx for async HTTP calls
- Pydantic and pydantic-settings for configuration
- structlog for structured logging

## Testing and Quality

- pytest for unit and integration tests
- pytest-asyncio for async test support
- pytest-mock and respx for mocking
- ruff for linting and formatting
- mypy for static type checking

## Development Constraints

- All I/O-bound operations should be async where practical
- Environment variables are the primary configuration mechanism
- No secrets committed to version control
- Test-driven development is the default workflow
