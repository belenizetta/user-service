from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = Field(default=True)  # Add this field with default value True

    class Config:
        orm_mode = True