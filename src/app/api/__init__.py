from fastapi import FastAPI
from src.app.api import router
from src.app.models import User

app = FastAPI()

@app.post("/users/")
async def create_user(user: User):
    hashed_password = await hash_password(user.password)
    user.hashed_password = hashed_password
    return user

async def hash_password(password):
    # Implement your password hashing logic here
    return password  # Placeholder for actual hashing logic