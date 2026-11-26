from uuid import UUID

from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.repositories.film import FilmRepository
from app.models.films import FilmORM
from app.schemas.films import FilmUpdateSchema , FilmCreateSchema
from app.core.categories import CATEGORIES

class FilmService:

    def __init__(self, db:Session):
        self.db = db
        self.film_repository = FilmRepository(db)

    def get_all_films(self):
        result = self.film_repository.get_all_films()
        return result

    def get_films_by_category(self, category: str):
        if category in CATEGORIES:
            result = self.film_repository.get_all_films_by_category(category)
        else:
            raise HTTPException(status_code=400, detail="Category is required")
        return result

    def get_film_by_id(self, id: UUID):
        result = self.film_repository.get_film_by_id(id)
        return result

    def add_film(self, payload: FilmCreateSchema):

        existing = self.film_repository.get_by_film_name(payload.film_name)
        if existing:
            raise HTTPException(status_code=409, detail="Film already exists")

        new_film = self.film_repository.add_film(FilmORM(
            film_name=payload.film_name,
            category=payload.category,
            watched=payload.watched
        ))

        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=409, detail="Film already exists")
        except SQLAlchemyError:
            self.db.rollback()
            raise

        return new_film

    def update_film(self, id: UUID, payload: FilmUpdateSchema):
        film = self.film_repository.get_film_by_id(id)
        if not film:
            raise HTTPException(status_code=404, detail="Film not found")

        film.watched = payload.watched

        try:
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
        return film
        

    def delete_film(self, id: UUID):
        film = self.film_repository.get_film_by_id(id)
        if not film:
            raise HTTPException(status_code=404, detail="Film not found")
        self.film_repository.delete_film(film)
        try:
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
        return {"messege":"deleted"}
