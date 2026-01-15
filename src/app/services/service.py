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
        try:
            existing = self.db.execute(select(User).where(User.email == payload.email)).scalar_one_or_none()
            if existing:
                raise HTTPException(status_code=400, detail="Email already exists")
            entity = User(name=payload.name, email=payload.email, password=payload.password)
            self.db.add(entity)
            self.db.commit()
            self.db.refresh(entity)
            return UserResponse(id=entity.id, name=entity.name, email=entity.email)
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Database integrity error")

    def list(self) -> list[UserResponse]:
        try:
            service = UserService(self.db)
            return service.list()
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Database integrity error")

    def get(self, entity_id: int) -> UserResponse | None:
        try:
            service = UserService(self.db)
            return service.get(entity_id)
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Database integrity error")

    def update(self, entity_id: int, payload: UserUpdateRequest) -> UserResponse | None:
        try:
            service = UserService(self.db)
            return service.update(entity_id, payload)
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Database integrity error")

    def delete(self, entity_id: int) -> bool:
        try:
            service = UserService(self.db)
            return service.delete(entity_id)
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Database integrity error")