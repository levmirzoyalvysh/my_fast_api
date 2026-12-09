

from sqlalchemy import select
from uuid import UUID
from sqlalchemy.orm import Session



from app.models.anime import AnimeORM



class AnimeRepository():
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        stmt = select(AnimeORM)
        result = self.db.scalars(stmt).all()
        return result

    def get_anime_by_id(self, anime_id: UUID):
        stmt = select(AnimeORM).where(AnimeORM.id == anime_id)
        result = self.db.scalar(stmt)
        return result

    def get_by_category(self, category: str):
        stmt = select(AnimeORM).where(AnimeORM.category == category)
        result = self.db.scalars(stmt).all()
        return result

    def get_anime_by_name(self, name: str):
        stmt = select(AnimeORM).where(AnimeORM.anime_name == name)
        result = self.db.execute(stmt).scalar()
        return result


    def create_anime(self, anime:AnimeORM):
        self.db.add(anime)
        self.db.commit()
        return anime

    def delete_anime(self, anime: AnimeORM):
        self.db.delete(anime)
        self.db.commit()
