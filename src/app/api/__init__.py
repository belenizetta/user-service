from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    timezone: str  # New field

router = APIRouter()

@router.post("/users")
async def create_user(user: User):
    if not user.name or not user.email or not user.timezone:
        raise HTTPException(status_code=400, detail="All fields are required")
    return user