from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import UserORM
from app.repositories.user import UserRepository
from app.schemas.user import UserCreateSchema


class UserService:
    def __init__(self, db: Session):
        self.db = db
        self.user_repository = UserRepository(db)

    def register_user(self, payload: UserCreateSchema):
        if self.user_repository.get_by_username(payload.username):
            raise HTTPException(status_code=409, detail="Username already exists")
        if self.user_repository.get_by_email(payload.email):
            raise HTTPException(status_code=409, detail="Email already exists")

        new_user = self.user_repository.add_user(
            UserORM(
                username=payload.username,
                email=payload.email,
                hashed_password=hash_password(payload.password),
            )
        )

        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=409, detail="User already exists") from None
        except SQLAlchemyError:
            self.db.rollback()
            raise

        return new_user

    def login_user(self, username: str, password: str):
        user = self.user_repository.get_by_username(username)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid username or password")
        return user
