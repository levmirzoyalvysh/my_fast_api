from uuid import UUID

from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.repositories.anime import AnimeRepository
from app.models.anime import AnimeORM
from app.schemas.anime import AnimeUpdateSchema , AnimeCreateSchema
from app.core.anime_categories import ANIME_CATEGORIES


class AnimeService():
    def __init__(self, db:Session):
            self.db = db
            self.anime_repository = AnimeRepository(db)

    def get_all_anime(self):
        return self.anime_repository.get_all()

    def get_anime_by_category(self, anime_category: str):
        if anime_category in ANIME_CATEGORIES:
               return self.anime_repository.get_by_category(anime_category)
        else:
            raise HTTPException(status_code=404, detail="Anime category not found")
             

    def create_anime(self, payload:AnimeCreateSchema):
        existing = self.anime_repository.get_anime_by_name(name=payload.anime_name)
        if existing:
            raise HTTPException(status_code=400, detail="Anime already exists") 
        else:
            new_anime = self.anime_repository.create_anime(AnimeORM(anime_name=payload.anime_name,
                                                                    category=payload.category,
                                                                    watched=payload.watched))

        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=409, detail="Film already exists")
        except SQLAlchemyError:
            self.db.rollback()
            raise

        return new_anime

    def update_anime(self, anime_id: UUID, payload: AnimeUpdateSchema):
        anime = self.anime_repository.get_anime_by_id(anime_id)
        if not anime:
            raise HTTPException(status_code=404, detail="Anime not found")

        anime.watched = payload.watched

        try:
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
        return anime

    def delete_anime(self, anime_id: UUID):
        anime_to_delete = self.anime_repository.get_anime_by_id(anime_id)
        if not anime_to_delete:
            raise HTTPException(status_code=404, detail="Anime not found")

        self.anime_repository.delete_anime(anime_to_delete)

        try:
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise

        return {"massage":"Anime deleted"}