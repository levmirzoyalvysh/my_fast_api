from uuid import UUID

from pydantic import BaseModel, ConfigDict


class UserCreateSchema(BaseModel):
    username: str
    email: str
    password: str


class UserResponseSchema(BaseModel):
    id: UUID
    username: str
    email: str
    model_config = ConfigDict(from_attributes=True)
