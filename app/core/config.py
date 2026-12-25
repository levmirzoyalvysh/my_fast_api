import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60


def get_settings() -> Settings:
    return Settings(
        DATABASE_URL=os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg://user:pass@db:5432/dbname",
        ),
        SECRET_KEY=os.getenv(
            "SECRET_KEY",
            "dev-secret-change-me-32-bytes-minimum-key",
        ),
    )
