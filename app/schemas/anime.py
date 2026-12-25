from uuid import UUID

from pydantic import BaseModel, ConfigDict


class AnimeSchema(BaseModel):
    anime_name: str
    category: str
    watched: bool = False


class AnimeResponseSchema(AnimeSchema):
    id: UUID
    model_config = ConfigDict(from_attributes=True)


class AnimeCreateSchema(AnimeSchema):
    pass


class AnimeUpdateSchema(BaseModel):
    watched: bool = True
