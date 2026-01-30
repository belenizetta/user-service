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

def validate_email(email: str) -> bool:
    # Implement your email validation logic here
    # For example, using a regular expression or a library like `email-validator`
    # For simplicity, let's assume a basic validation
    return "@" in email and "." in email

# Update the router to import and use the validate_email function
from src.app.schemas.requests import UserCreateRequest, UserUpdateRequest

class UserCreateRouter:
    def __init__(self, db):
        self.db = db

    def create_user(self, request: UserCreateRequest):
        if not validate_email(request.email):
            raise ValueError("Invalid email format")
        # Rest of the create user logic
        pass

class UserUpdateRouter:
    def __init__(self, db):
        self.db = db

    def update_user(self, request: UserUpdateRequest):
        if not validate_email(request.email):
            raise ValueError("Invalid email format")
        # Rest of the update user logic
        pass