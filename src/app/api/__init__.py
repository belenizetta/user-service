from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.app.api.dependencies import get_db
from src.app.api.schemas import OrderCreate, Order
from src.app.models import OrderModel
from src.app.services.stock_service import validate_stock

router = APIRouter()

@router.post("/orders", response_model=Order)
async def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    # Validate stock before creating order
    validate_stock(order.items, db)
    
    # Create order in the database
    order_model = OrderModel(**order.dict())
    db.add(order_model)
    db.commit()
    db.refresh(order_model)
    
    return order_model