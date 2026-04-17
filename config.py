from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic_settings.sources import PydanticBaseSettingsSource

_ENV_FILE = Path(__file__).resolve().parent / ".env"


class Settings(BaseSettings):
    """Значения берутся только из файла `.env` (не из переменных окружения ОС)."""

    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        # По умолчанию env_settings идёт после dotenv и перезаписывает .env — отключаем.
        # file_secret_settings (каталог секретов вроде /run/secrets) тоже не используем.
        return (init_settings, dotenv_settings)

    database_url: str = "sqlite:///./app.db"
    secret_key: str = "super_secret_key_for_demo_project_change_me"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    redis_url: str = "redis://localhost:6379/0"


@lru_cache
def get_settings() -> Settings:
    if not _ENV_FILE.is_file():
        raise FileNotFoundError(f"Ожидается файл с настройками: {_ENV_FILE}")
    return Settings()
