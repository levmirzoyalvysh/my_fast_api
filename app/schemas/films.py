from uuid import UUID

from pydantic import BaseModel, ConfigDict


class FilmSchema(BaseModel):
    film_name: str
    category: str
    watched: bool = False


class FilmResponseSchema(FilmSchema):
    id: UUID
    model_config = ConfigDict(from_attributes=True)


class FilmCreateSchema(FilmSchema):
    pass


class FilmUpdateSchema(BaseModel):
    watched: bool = True
