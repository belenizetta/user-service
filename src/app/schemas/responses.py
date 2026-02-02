# src/app/controllers/orders.py
from fastapi import FastAPI, HTTPException
from src.app.schemas.responses import OrderResponse
from src.app.services.stock_validation import validate_stock

app = FastAPI()

@app.post("/orders/")
async def create_order(order_data: dict):
    # Assume this function creates an order
    order = OrderResponse(**order_data)
    # Validate stock
    stock_validation = StockValidation(product_id=order.order_items[0]["product_id"], quantity=order.order_items[0]["quantity"])
    if not validate_stock(stock_validation):
        raise HTTPException(status_code=400, detail="Insufficient stock")
    # Create order
    # ...
    return order