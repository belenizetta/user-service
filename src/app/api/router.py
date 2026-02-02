from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..services.service import UserService
from ..schemas.requests import UserCreateRequest, UserUpdateRequest
from ..schemas.responses import UserResponse

router = APIRouter(prefix="/users", tags=["Users"])


class StockValidationService:
    def __init__(self, db: Session):
        self.db = db

    def validate_stock(self, product_id, quantity):
        # Implement stock validation logic here
        # For example, check if the product exists and if the quantity is available
        pass


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreateRequest, db: Session = Depends(get_db)):
    service = UserService(db)
    stock_validation_service = StockValidationService(db)
    stock_validation_service.validate_stock(payload.product_id, payload.quantity)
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
    stock_validation_service = StockValidationService(db)
    stock_validation_service.validate_stock(payload.product_id, payload.quantity)
    updated = service.update(user_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    stock_validation_service = StockValidationService(db)
    stock_validation_service.validate_stock(payload.product_id, payload.quantity)
    deleted = service.delete(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return None