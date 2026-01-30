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
    # For example, using a regular expression or a library like email-validator
    # This is a placeholder for the actual validation logic
    return True  # Replace with actual validation logic

# Update the router to import the validate_email function and use it
from src.app.schemas.requests import UserCreateRequest, UserUpdateRequest

class UserCreateHandler:
    def __init__(self, validate_email):
        self.validate_email = validate_email

    def handle(self, request: UserCreateRequest):
        if not self.validate_email(request.email):
            raise ValueError("Invalid email address")
        # Rest of the logic for handling user creation
        pass

class UserUpdateHandler:
    def __init__(self, validate_email):
        self.validate_email = validate_email

    def handle(self, request: UserUpdateRequest):
        if not self.validate_email(request.email):
            raise ValueError("Invalid email address")
        # Rest of the logic for handling user update
        pass