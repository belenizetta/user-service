from pydantic import BaseModel, EmailStr, ConfigDict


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


class OrderResponse(BaseModel):
    id: int
    user_id: int
    order_items: list[dict]  # Assuming order_items is a list of dictionaries

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"id": 1, "user_id": 1, "order_items": [{"product_id": 1, "quantity": 2}]}
            ]
        }
    )