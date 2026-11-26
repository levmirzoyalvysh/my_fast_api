from sqlalchemy import select
from uuid import UUID
from sqlalchemy.orm import Session



from app.models.films import FilmORM


class FilmRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_film_name(self, film_name: str):
        stmt = select(FilmORM).where(FilmORM.film_name == film_name)
        result = self.db.execute(stmt).scalar()
        return result

    def get_all_films(self):
        stmt = select(FilmORM)
        result = self.db.execute(stmt).scalars().all()
        return result

    def get_all_films_by_category(self, category: str):
        return self.db.scalars(select(FilmORM).where(FilmORM.category == category)).all()

    def get_film_by_id(self, id: UUID):
        return self.db.scalar(select(FilmORM).filter(FilmORM.id == id))

    def add_film(self, film: FilmORM):
        self.db.add(film)
        self.db.flush()
        return film

    def delete_film(self, film: FilmORM):
        self.db.delete(film)
        


