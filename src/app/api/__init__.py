from fastapi import FastAPI, HTTPException
from src.app.api import router
from src.app.models import User

app = FastAPI()

@app.post("/users/", response_model=User)
async def register_user(user: User):
    try:
        # Check if user already exists
        existing_user = await User.query.filter_by(email=user.email).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already exists")
        
        # Create new user
        new_user = User(email=user.email, name=user.name)
        await new_user.save()
        
        return new_user
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))