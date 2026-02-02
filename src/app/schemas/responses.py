from pydantic import BaseModel, EmailStr, ConfigDict
from fastapi import HTTPException, status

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

class UserAlreadyExistsError(Exception):
    pass

def register_user(email: EmailStr):
    # Assume this function checks if the email already exists in the database
    if email_exists_in_database(email):
        raise UserAlreadyExistsError("Email already exists")

    # If the email does not exist, proceed with registration
    # ...

    return UserResponse(id=1, name="Alice", email=email)