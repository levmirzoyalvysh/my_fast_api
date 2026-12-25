from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.api.dependencies import get_current_user, get_user_service
from app.core.security import create_access_token
from app.models.user import UserORM
from app.schemas.user import UserCreateSchema, UserResponseSchema
from app.services.user import UserService

router = APIRouter(prefix="/auth", tags=["users"])


@router.post("/register", response_model=UserResponseSchema)
def register(payload: UserCreateSchema, user_service: UserService = Depends(get_user_service)):
    return user_service.register_user(payload)


@router.post("/login")
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    user_service: UserService = Depends(get_user_service),
):
    user = user_service.login_user(form.username, form.password)
    return {
        "access_token": create_access_token(str(user.id)),
        "token_type": "bearer",
    }


@router.get("/me", response_model=UserResponseSchema)
def read_me(current_user: UserORM = Depends(get_current_user)):
    return current_user
