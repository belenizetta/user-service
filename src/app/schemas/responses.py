from pydantic import BaseModel, EmailStr, ConfigDict


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    bio: str = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"id": 1, "name": "Alice", "email": "alice@example.com", "bio": "Software engineer"}
            ]
        }
    )