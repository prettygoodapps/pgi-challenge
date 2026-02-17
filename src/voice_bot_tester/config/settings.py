"""Application settings and configuration."""

from pydantic import AnyHttpUrl, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration loaded from environment variables."""

    twilio_account_sid: str = Field(..., validation_alias="TWILIO_ACCOUNT_SID")
    twilio_auth_token: SecretStr = Field(..., validation_alias="TWILIO_AUTH_TOKEN")
    twilio_phone_number: str = Field(..., validation_alias="TWILIO_PHONE_NUMBER")

    llm_provider: str = Field(default="openai", validation_alias="LLM_PROVIDER")
    llm_api_endpoint: AnyHttpUrl = Field(..., validation_alias="LLM_API_ENDPOINT")
    llm_api_key: SecretStr = Field(..., validation_alias="LLM_API_KEY")
    llm_model: str = Field(..., validation_alias="LLM_MODEL")
    llm_api_format: str = Field(default="openai", validation_alias="LLM_API_FORMAT")
    llm_timeout: int = Field(default=30, validation_alias="LLM_TIMEOUT")
    llm_max_retries: int = Field(default=3, validation_alias="LLM_MAX_RETRIES")

    transcription_service: str = Field(
        default="twilio", validation_alias="TRANSCRIPTION_SERVICE"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
