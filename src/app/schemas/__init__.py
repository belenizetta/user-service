from datetime import datetime
from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    timezone: str  # New field

class UserRequest(BaseModel):
    name: str
    email: str
    timezone: str  # New field

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    timezone: str  # New field