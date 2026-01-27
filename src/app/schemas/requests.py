from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreateRequest(BaseModel):
    name: str
    email: EmailStr
    hashed_password: str

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice", "email": "alice@example.com", "hashed_password": "hashed_secret"}
            ]
        }
    )


class UserUpdateRequest(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    hashed_password: str | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice Smith", "email": "alice.smith@example.com", "hashed_password": "hashed_newsecret"}
            ]
        }
    )