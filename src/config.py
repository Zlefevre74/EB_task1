from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from decimal import Decimal

class Settings(BaseSettings):
    postgres_url: str
    invoicing_service_url: str
    invoice_amount: Decimal

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent /".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()