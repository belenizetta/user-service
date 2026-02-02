from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    product_id: Mapped[int] = mapped_column(Integer, nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    def __repr__(self):
        return f"Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity})"


class OrderService:
    def __init__(self, order_repo):
        self.order_repo = order_repo

    def create_order(self, user_id, product_id, quantity):
        # Validate stock before creating order
        if not self.order_repo.has_stock(product_id, quantity):
            raise ValueError("Insufficient stock")

        # Create order
        order = Order(user_id=user_id, product_id=product_id, quantity=quantity)
        self.order_repo.save(order)
        return order


class OrderRepository:
    def __init__(self):
        # Initialize database connection
        pass

    def has_stock(self, product_id, quantity):
        # Check if there is enough stock in the database
        return True  # Placeholder for actual stock check

    def save(self, order):
        # Save the order to the database
        pass  # Placeholder for actual database save