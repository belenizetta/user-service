from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional
from fastapi import HTTPException, status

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

class User:
    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password

    def __repr__(self):
        return f"User(name={self.name}, email={self.email}, password={self.password})"

class UserService:
    def __init__(self, users):
        self.users = users

    def register_user(self, user):
        if user in self.users:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")
        self.users.append(user)
        return user

    def update_user(self, user_id, updated_user):
        for user in self.users:
            if user.id == user_id:
                user.name = updated_user.name
                user.email = updated_user.email
                user.password = updated_user.password
                return user
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

# Example usage
users = [User("Alice", "alice@example.com", "secret")]
user_service = UserService(users)

try:
    new_user = user_service.register_user(User("Alice", "alice@example.com", "secret"))
    print(new_user)
except HTTPException as e:
    print(e)

try:
    updated_user = user_service.update_user(1, User("Alice Smith", "alice.smith@example.com", "newsecret"))
    print(updated_user)
except HTTPException as e:
    print(e)