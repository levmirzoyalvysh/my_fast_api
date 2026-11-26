from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str


def get_settings():
    return Settings(
        DATABASE_URL="postgresql+psycopg://postgres:admin@127.0.0.1:25432/postgres"
    )