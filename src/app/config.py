import os
from functools import lru_cache

class Settings:
    SERVICE_NAME: str = os.getenv("SERVICE_NAME", "user-service")
    DB_HOST: str = os.getenv("POSTGRES_HOST", "localhost")  # Change this to your PostgreSQL host
    DB_PORT: str = os.getenv("POSTGRES_PORT", "5432")  # Change this to your PostgreSQL port
    DB_NAME: str = os.getenv("POSTGRES_DB", "user_service")  # Change this to your PostgreSQL database name
    DB_USER: str = os.getenv("POSTGRES_USER", "postgres")  # Change this to your PostgreSQL username
    DB_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "postgres")  # Change this to your PostgreSQL password
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}",
    )

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()