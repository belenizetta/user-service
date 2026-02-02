# src/app/api/router.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import get_session
from src.models.user import User
from src.schemas.requests import CreateUserRequest
from src.schemas.responses import UserResponse

router = APIRouter(prefix="/users")

@router.post("/", response_model=UserResponse)
async def create_user(
    request: CreateUserRequest,
    session: Session = Depends(get_session),
):
    user = User(name=request.name, email=request.email, password=request.password)
    session.add(user)
    session.commit()
    return user

@router.get("/{id}", response_model=UserResponse)
async def get_user(
    id: int,
    session: Session = Depends(get_session),
):
    user = session.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{id}", response_model=UserResponse)
async def update_user(
    id: int,
    request: CreateUserRequest,
    session: Session = Depends(get_session),
):
    user = session.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.name = request.name
    user.email = request.email
    user.password = request.password
    session.commit()
    return user

@router.delete("/{id}")
async def delete_user(
    id: int,
    session: Session = Depends(get_session),
):
    user = session.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return {"detail": "User deleted"}