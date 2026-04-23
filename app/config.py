from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "real-estate-ai-triage-sample"
    environment: str = "dev"
    model_name: str = "gpt-4o-mini"
    ai_timeout_seconds: float = 8.0
    ai_retry_attempts: int = 2
    log_level: str = "INFO"
    redact_message_chars: int = 120

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
