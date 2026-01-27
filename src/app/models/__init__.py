from datetime import datetime
from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    timezone: str  # New field

class UserCreate(BaseModel):
    name: str
    email: str
    timezone: str  # New field