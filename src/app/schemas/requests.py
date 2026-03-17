from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreateRequest(BaseModel):
    name: str
    email: EmailStr
    password: str

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice", "email": "alice@example.com", "password": "secret"}
            ]
        }
    )


class UserUpdateRequest(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice Smith", "email": "alice.smith@example.com", "password": "newsecret"}
            ]
        }
    )


class User(BaseModel):
    id: int
    name: str
    email: EmailStr
    password: str
    phone: str  # New field for phone number

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"id": 1, "name": "Alice", "email": "alice@example.com", "password": "secret", "phone": "123-456-7890"}
            ]
        }
    )