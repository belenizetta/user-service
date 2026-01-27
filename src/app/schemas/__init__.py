from pydantic import BaseModel

class User(BaseModel):
    username: str
    hashed_password: str
    email: str
    created_at: datetime
    updated_at: datetime