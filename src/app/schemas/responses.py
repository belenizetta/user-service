from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool  # Add this field

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"id": 1, "name": "Alice", "email": "alice@example.com", "is_active": True}
            ]
        }
    )