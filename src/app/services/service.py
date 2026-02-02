from sqlalchemy.orm import Session
from sqlalchemy import select
from ..models.models import User
from ..schemas.requests import UserCreateRequest, UserUpdateRequest
from ..schemas.responses import UserResponse
from fastapi import HTTPException

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: UserCreateRequest) -> UserResponse:
        existing = self.db.execute(select(User).where(User.email == payload.email)).scalar_one_or_none()
        if existing:
            raise HTTPException(status_code=400, detail="Email already exists")
        entity = User(name=payload.name, email=payload.email, password=payload.password)
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return UserResponse(id=entity.id, name=entity.name, email=entity.email)

    def list(self) -> list[UserResponse]:
        rows = self.db.execute(select(User)).scalars().all()
        return [UserResponse(id=r.id, name=r.name, email=r.email) for r in rows]

    def get(self, entity_id: int) -> UserResponse | None:
        row = self.db.execute(select(User).where(User.id == entity_id)).scalar_one_or_none()
        if not row:
            return None
        return UserResponse(id=row.id, name=row.name, email=row.email)

    def update(self, entity_id: int, payload: UserUpdateRequest) -> UserResponse | None:
        row = self.db.execute(select(User).where(User.id == entity_id)).scalar_one_or_none()
        if not row:
            return None
        if payload.email and payload.email != row.email:
            conflict = self.db.execute(select(User).where(User.email == payload.email)).scalar_one_or_none()
            if conflict:
                raise HTTPException(status_code=400, detail="Email already exists")
        if payload.name is not None:
            row.name = payload.name
        if payload.email is not None:
            row.email = payload.email
        if payload.password is not None:
            row.password = payload.password
        self.db.commit()
        self.db.refresh(row)
        return UserResponse(id=row.id, name=row.name, email=row.email)

    def delete(self, entity_id: int) -> bool:
        row = self.db.execute(select(User).where(User.id == entity_id)).scalar_one_or_none()
        if not row:
            return False
        self.db.delete(row)
        self.db.commit()
        return True

# Function to validate stock
def validate_stock(stock):
    if stock <= 0:
        raise HTTPException(status_code=400, detail="Stock must be greater than 0")

# Move the validation logic to a separate function
def create_user_with_stock_validation(payload: UserCreateRequest, stock: int) -> UserResponse:
    validate_stock(stock)
    existing = self.db.execute(select(User).where(User.email == payload.email)).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")
    entity = User(name=payload.name, email=payload.email, password=payload.password, stock=stock)
    self.db.add(entity)
    self.db.commit()
    self.db.refresh(entity)
    return UserResponse(id=entity.id, name=entity.name, email=entity.email, stock=entity.stock)