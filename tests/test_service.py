from src.app.services.service import UserService
from src.app.schemas.requests import UserCreateRequest, UserUpdateRequest

def validate_email(email):
    # Implement your email validation logic here
    # For example, using a regular expression or a library like email-validator
    # For simplicity, let's assume a basic check
    return "@" in email

def test_service_crud():
    db = setup_sqlite()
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