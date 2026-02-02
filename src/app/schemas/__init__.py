from fastapi import HTTPException, status
from pydantic import BaseModel, ValidationError

class OrderRequest(BaseModel):
    product_id: int
    quantity: int

class OrderResponse(BaseModel):
    order_id: int
    status: str

class OrderService:
    def validate_stock(self, product_id, quantity):
        # Implement stock validation logic here
        # For example, check if stock is sufficient
        if quantity > self.stock[product_id]:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient stock")
        return True

class OrderController:
    def __init__(self, order_service):
        self.order_service = order_service

    def create_order(self, request: OrderRequest):
        try:
            # Validate stock before creating order
            if not self.order_service.validate_stock(request.product_id, request.quantity):
                return {"error": "Insufficient stock"}

            # Create order logic here
            order_id = 123  # Dummy order ID
            status = "Pending"
            return {"order_id": order_id, "status": status}
        except ValidationError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

# Usage
order_service = OrderService()
order_controller = OrderController(order_service)
response = order_controller.create_order(OrderRequest(product_id=1, quantity=10))
print(response)