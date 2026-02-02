from pydantic import BaseModel, EmailStr, ConfigDict
from typing import List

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
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice Smith", "email": "alice.smith@example.com", "password": "newsecret"}
            ]
        }
    )

class OrderCreateRequest(BaseModel):
    user_id: int
    items: List[dict]  # Assuming items are represented as a list of dictionaries

    def validate_stock(self, stock):
        # Implement stock validation logic here
        # For example, check if the requested items are available in stock
        pass

    def create_order(self):
        # Implement order creation logic here
        # For example, save the order to the database
        pass