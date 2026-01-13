from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreateRequest(BaseModel):
    name: str
    email: EmailStr
    password: str
    country: str = 'AR'

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice", "email": "alice@example.com", "password": "secret", "country": "AR"}
            ]
        }
    )


class UserUpdateRequest(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    country: str | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice Smith", "email": "alice.smith@example.com", "password": "newsecret", "country": "AR"}
            ]
        }
    )