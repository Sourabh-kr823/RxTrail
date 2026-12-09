from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All configuration comes from environment variables (or a .env file)."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://rxtrail:rxtrail@localhost:5432/rxtrail"
    redis_url: str = "redis://localhost:6379/0"


settings = Settings()