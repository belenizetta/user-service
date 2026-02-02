from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional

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
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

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
    is_active: bool

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"id": 1, "name": "Alice", "email": "alice@example.com", "is_active": True},
                {"id": 2, "name": "Bob", "email": "bob@example.com", "is_active": False}
            ]
        }
    )