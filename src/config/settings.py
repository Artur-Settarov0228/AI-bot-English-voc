from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    APP_ENV: str = "development"
    LOG_LEVEL: str = "INFO"

    # Telegram
    BOT_TOKEN: str = "placeholder_token"
    BOT_DROP_PENDING_UPDATES: bool = True

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/english_ai_db"
    DB_ECHO: bool = False

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # Gemini
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL_FAST: str = "gemini-3-flash-preview"
    GEMINI_MODEL_PRO: str = "gemini-3-flash-preview"

    # Media Storage
    MEDIA_STORAGE_PATH: str = "./media"


settings = Settings()
