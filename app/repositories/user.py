from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import UserORM


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_username(self, username: str):
        return self.db.scalar(select(UserORM).where(UserORM.username == username))

    def get_by_email(self, email: str):
        return self.db.scalar(select(UserORM).where(UserORM.email == email))

    def get_by_id(self, id: UUID):
        return self.db.get(UserORM, id)

    def add_user(self, user: UserORM):
        self.db.add(user)
        self.db.flush()
        return user
