import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.app.models.models import Base
from src.app.services.service import UserService
from src.app.schemas.requests import UserCreateRequest, UserUpdateRequest

def setup_postgresql():
    url = "postgresql://username:password@localhost:5432/your_database_name"
    engine = create_engine(url, future=True)
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()

def test_service_crud():
    db = setup_postgresql()
    service = UserService(db)

    created = service.create(UserCreateRequest(name="Alice", email="alice@example.com", password="x"))
    assert created.id > 0
    assert created.name == "Alice"

    listed = service.list()
    assert len(listed) == 1

    fetched = service.get(created.id)
    assert fetched is not None

    updated = service.update(created.id, UserUpdateRequest(name="Alice S"))
    assert updated.name == "Alice S"

    ok = service.delete(created.id)
    assert ok is True
    assert service.get(created.id) is None