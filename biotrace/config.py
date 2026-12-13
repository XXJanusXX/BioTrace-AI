"""Central configuration with safe defaults."""

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    """Runtime settings; secrets must be supplied through environment variables."""

    environment: str = os.getenv("BIOTRACE_ENV", "development")
    log_level: str = os.getenv("BIOTRACE_LOG_LEVEL", "INFO")
    huggingface_token: str | None = os.getenv("HUGGINGFACE_TOKEN")
    api_base_url: str | None = os.getenv("BIOTRACE_API_BASE_URL")


settings = Settings()
