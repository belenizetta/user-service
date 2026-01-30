from fastapi import APIRouter, HTTPException
from pydantic import EmailStr

router = APIRouter()

def validate_email(email: EmailStr):
    if not email:
        raise HTTPException(status_code=400, detail="Email is required")
    if not email.endswith("@example.com"):
        raise HTTPException(status_code=400, detail="Email must be from example.com")
    return True

@router.post("/users")
async def create_user(email: EmailStr):
    if not validate_email(email):
        return {"message": "Invalid email"}
    # Create user logic here
    return {"message": "User created successfully"}