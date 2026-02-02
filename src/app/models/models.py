from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer
from sqlalchemy.exc import IntegrityError

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)

    def __repr__(self):
        return f"User(id={self.id}, name={self.name}, email={self.email})"

    def save(self):
        try:
            self.session.add(self)
            self.session.commit()
        except IntegrityError as e:
            self.session.rollback()
            raise ValueError(f"Email already exists: {e}")