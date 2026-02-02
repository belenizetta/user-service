from __future__ import annotations
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import os

from src.app.models.models import Base

config = context.config
fileConfig(config.config_file_name)


def get_url() -> str:
    url = os.getenv("DATABASE_URL")
    if url:
        return url
    host = os.getenv("POSTGRES_HOST", "db")
    port = os.getenv("POSTGRES_PORT", "5432")
    db = os.getenv("POSTGRES_DB", "user_service")
    user = os.getenv("POSTGRES_USER", "postgres")
    pwd = os.getenv("POSTGRES_PASSWORD", "postgres")
    return f"postgresql+psycopg://{user}:{pwd}@{host}:{port}/{db}"


target_metadata = Base.metadata


def validate_stock(order_id: int) -> bool:
    # Implement stock validation logic here
    # For example, check if the stock is sufficient
    return True  # Placeholder return value


def create_order(order_id: int) -> None:
    if not validate_stock(order_id):
        raise ValueError("Insufficient stock")

    # Existing logic to create the order
    # ...

# Existing code for running migrations