
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    APP_NAME: str = "ev-energy-infrastructure-pipeline"
    APP_ENV: str = "development"
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"

    DB_HOST: str = "localhost"
    DB_PORT: int = 5435
    DB_NAME: str = "ev_energy"
    DB_USER: str = "ev_energy_admin"
    DB_PASSWORD: str = "change_me"

    OPEN_CHARGE_MAP_API_KEY: str = ""

    DEFAULT_COUNTRY_CODE: str = "ZA"
    DEFAULT_COUNTRY_NAME: str = "South Africa"

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )


settings = Settings()
