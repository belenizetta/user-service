from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"id": 1, "name": "Alice", "email": "alice@example.com"}
            ]
        }
    )

def validate_email(email: str) -> bool:
    # Implement your email validation logic here
    # For example, using a regular expression or a library like email-validator
    # This is a placeholder for the actual validation logic
    return True  # Placeholder return value

class UserResponseWithValidation(UserResponse):
    email: EmailStr = None

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.email is None:
            self.email = validate_email(self.email)