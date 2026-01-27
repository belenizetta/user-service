from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..services.service import UserService
from ..schemas.requests import UserCreateRequest, UserUpdateRequest
from ..schemas.responses import UserResponse


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreateRequest, db: Session = Depends(get_db)):
    service = UserService(db)
    hashed_password = service.hash_password(payload.password)  # Renombrar campo 'password' a 'hashed_password'
    payload.hashed_password = hashed_password  # Actualizar campo 'password' a 'hashed_password'
    return service.create(payload)


@router.get("", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.list()


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, payload: UserUpdateRequest, db: Session = Depends(get_db)):
    service = UserService(db)
    hashed_password = service.hash_password(payload.hashed_password)  # Renombrar campo 'password' a 'hashed_password'
    payload.hashed_password = hashed_password  # Actualizar campo 'password' a 'hashed_password'
    updated = service.update(user_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    deleted = service.delete(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return None