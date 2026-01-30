from typing import Optional
from app.models.models import User

def validate_email(email: str) -> bool:
    # Implement your email validation logic here
    # For example, using a regular expression or a library like `email-validator`
    # This is a placeholder for the actual validation logic
    return True  # Placeholder return value

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)

    @classmethod
    def create_user(cls, name: str, email: str, password: str) -> User:
        if not validate_email(email):
            raise ValueError("Invalid email")
        user = cls(name=name, email=email, password=password)
        return user