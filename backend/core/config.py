from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    ENV: str = "dev"
    DEBUG: bool = True
    OPENAI_API_KEY: str | None = None
    GOOGLE_CLIENT_ID: str | None = None
    GOOGLE_CLIENT_SECRET: str | None = None
    GOOGLE_REFRESH_TOKEN: str | None = None
    SENDER_EMAIL: str | None = None
    DATABASE_URL: str = "sqlite:///./storage/hr_agent.db"
    CORS_ALLOWED_ORIGINS: list[str] = ["*"]
    BASE_URL: str = "http://localhost:8000"
    TIMEZONE: str = "Asia/Kolkata"

    class Config:
        env_file = ".env"
        extra = "ignore"

@lru_cache
def get_settings():
    return Settings()

settings = get_settings()

