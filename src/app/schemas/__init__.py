from typing import *
from fastapi import HTTPException
from pydantic import EmailStr

def validate_email(email: EmailStr) -> None:
    if not email:
        raise HTTPException(status_code=400, detail="Email is required")
    if not email.is_valid():
        raise HTTPException(status_code=400, detail="Invalid email format")

# Update the router to import and use the validate_email function
from src.app.schemas import validate_email

@app.post("/users", response_model=User)
async def create_user(user: UserCreate):
    validate_email(user.email)
    # Rest of the code to create the user