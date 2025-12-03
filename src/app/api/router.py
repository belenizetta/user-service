from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class Role(BaseModel):
    name: str


class User(BaseModel):
    id: int
    username: str
    email: str
    role: Optional[Role] = None


@app.post("/users", response_model=User)
async def create_user(user: User):
    # Simulación de base de datos
    users = []
    for u in users:
        if u.username == user.username:
            raise HTTPException(status_code=400, detail="Username already exists")
    new_user = {
        "id": len(users) + 1,
        "username": user.username,
        "email": user.email,
        "role": user.role,
    }
    users.append(new_user)
    return new_user
