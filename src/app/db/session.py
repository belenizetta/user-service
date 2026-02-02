from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from ..config import get_settings


settings = get_settings()
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def validate_stock(order_id: int) -> bool:
    # Implement stock validation logic here
    # For example, check if the stock is sufficient for the order
    return True  # Placeholder return value