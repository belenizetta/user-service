from typing import Optional

from app.config import get_settings

class Order:
    def __init__(self, order_id: str, product_id: str, quantity: int):
        self.order_id = order_id
        self.product_id = product_id
        self.quantity = quantity

    def validate_stock(self) -> bool:
        # Simulate stock validation
        stock = get_settings().DB_STOCK
        return stock >= self.quantity

    def create(self):
        if not self.validate_stock():
            raise ValueError("Insufficient stock")
        # Simulate order creation
        print(f"Order created: {self.order_id}")

# Example usage
order = Order("123", "456", 10)
order.create()