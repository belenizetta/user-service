from fastapi import HTTPException, status
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    email: str

class UserAlreadyExistsError(Exception):
    pass

def register_user(user: User):
    try:
        # Simulate checking if email already exists
        if user.email in existing_emails:
            raise UserAlreadyExistsError("Email already exists")
        
        # Simulate saving user to database
        existing_emails.add(user.email)
        return {"message": "User registered successfully"}
    except UserAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))