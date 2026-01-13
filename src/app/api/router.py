from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..services.service import UserService
from ..schemas.requests import UserCreateRequest, UserUpdateRequest
from ..schemas.responses import UserResponse
from ..services.user_service_client import UserServiceClient


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_order(payload: UserCreateRequest, db: Session = Depends(get_db)):
    user_service_client = UserServiceClient()
    user = user_service_client.get_user(payload.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    service = UserService(db)
    return service.create(payload)


@router.get("", response_model=list[UserResponse])
def list_orders(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.list()


@router.get("/{order_id}", response_model=UserResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    order = service.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.put("/{order_id}", response_model=UserResponse)
def update_order(order_id: int, payload: UserUpdateRequest, db: Session = Depends(get_db)):
    service = UserService(db)
    order = service.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if payload.user_id and payload.user_id != order.user_id:
        user_service_client = UserServiceClient()
        user = user_service_client.get_user(payload.user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
    if payload.name is not None:
        order.name = payload.name
    if payload.email is not None:
        order.email = payload.email
    if payload.password is not None:
        order.password = payload.password
    service.update(order_id, payload)
    return order

@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    order = service.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    service.delete(order_id)
    return None