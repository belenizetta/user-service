from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.app.main import app
from src.app.db.session import get_db
from src.app.models.models import Base


def setup_sqlite():
    url = "sqlite+pysqlite:///:memory:"
    engine = create_engine(url, future=True)
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()


def override_get_db():
    SessionLocal = setup_sqlite()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_create_and_get_user():
    res = client.post("/users", json={"name": "Bob", "email": "bob@example.com", "password": "x"})
    assert res.status_code == 201
    user = res.json()
    uid = user["id"]

    res = client.get(f"/users/{uid}")
    assert res.status_code == 200
    assert res.json()["email"] == "bob@example.com"

    res = client.get("/users")
    assert res.status_code == 200
    assert len(res.json()) == 1

