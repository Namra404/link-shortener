"""Конфигурация приложения."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Настройки из переменных окружения."""

    database_url: str = "sqlite:///./shortener.db"
    short_id_length: int = 6
    secret_key: str = "dev-secret-change-in-production"

    class Config:
        env_file = ".env"


settings = Settings()
