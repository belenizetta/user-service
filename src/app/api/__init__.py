from fastapi import APIRouter

from src.app.api.schemas import UserCreate, UserRead, UserUpdate
from src.app.api.services import UserService

router = APIRouter()

@router.post("/users", response_model=UserRead)
async def create_user(user: UserCreate):
    return await UserService.create_user(user)

@router.get("/users/{user_id}", response_model=UserRead)
async def read_user(user_id: int):
    return await UserService.read_user(user_id)

@router.put("/users/{user_id}", response_model=UserRead)
async def update_user(user_id: int, user: UserUpdate):
    return await UserService.update_user(user_id, user)

@router.delete("/users/{user_id}")
async def delete_user(user_id: int):
    return await UserService.delete_user(user_id)