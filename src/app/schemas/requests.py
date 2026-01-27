from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime

class UserCreateRequest(BaseModel):
    name: str
    email: EmailStr
    password: str
    timezone: str  # New field

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice", "email": "alice@example.com", "password": "secret", "timezone": "UTC"},
            ]
        }
    )


class UserUpdateRequest(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    timezone: str | None = None  # New field

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice Smith", "email": "alice.smith@example.com", "password": "newsecret", "timezone": "America/New_York"},
            ]
        }
    )