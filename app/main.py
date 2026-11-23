from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Mapped, mapped_column, sessionmaker, DeclarativeBase, Session
from sqlalchemy import create_engine, select
from pydantic import BaseModel , Field
from uuid import uuid4 , UUID


class Base(DeclarativeBase):

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)

class FilmORM(Base):
    __tablename__ = "films"

    film_name: Mapped[str] = mapped_column()
    category: Mapped[str] = mapped_column()
    watched: Mapped[bool] = mapped_column(default=False)

    
    
class FilmSchema(BaseModel):

    film_name: str
    category: str
    watched: bool = False

class FilmResponseSchema(FilmSchema):

    film_id: UUID = Field(default_factory=uuid4)

class FilmCreateSchema(FilmSchema):
    pass

class FilmUpdateSchema(BaseModel):

    watched: bool = True



DATABASE_URL = "postgresql+psycopg://postgres:admin@127.0.0.1:25432/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def film_orm_to_model(film_orm: FilmORM):
    return FilmResponseSchema(
        film_id=film_orm.id,
        film_name=film_orm.film_name,
        category=film_orm.category,
        watched=film_orm.watched
    )


categories = ["Боевик", "Комедия", "Драма", "Ужасы", "Фантастика",
    "Фэнтези", "Триллер", "Детектив", "Мелодрама", "Мультфильм"]

@app.get("/categories")
def read_categories():
    return {"categories": categories}

@app.get("/films")
def list_films(db: Session = Depends(get_db)):
    films_from_db = db.scalars(select(FilmORM)).all()
    return [film_orm_to_model(film) for film in films_from_db]


@app.get("/films/{category}")
def list_by_category(category: str, db: Session = Depends(get_db)):
    formd_category = category.strip().capitalize()
    if formd_category not in categories:
        raise HTTPException(status_code=400, detail="Неверный формат категории")

    filtered_films = db.scalars(select(FilmORM).where(FilmORM.category == formd_category)).all()
    return [film_orm_to_model(film) for film in filtered_films]

@app.post("/films")
def add_film(payload: FilmSchema, db: Session = Depends(get_db)):
    existing = db.scalar(select(FilmORM).where(FilmORM.film_name == payload.film_name))
    if existing is not None:
        raise HTTPException(status_code=400, detail="Фильм уже существует")
    new_film = FilmORM(film_name=payload.film_name, category=payload.category)
    db.add(new_film)
    db.commit()
    return film_orm_to_model(new_film)

        
    

@app.patch("/films/{film_id}", response_model=FilmResponseSchema)
def update_film(film_id: UUID, payload: FilmUpdateSchema, db: Session = Depends(get_db)):
    film_to_update = db.scalar(select(FilmORM).where(FilmORM.id == film_id))
    if film_to_update is None:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    film_to_update.watched = payload.watched
    db.commit()
    return film_orm_to_model(film_to_update)
    
@app.delete("/films/{film_id}")
def delete_film(film_id: UUID, db: Session = Depends(get_db)):
    film_for_delete = db.scalar(select(FilmORM).where(FilmORM.id == film_id))
    db.delete(film_for_delete)
    db.commit()
    return {"message": "Фильм успешно удален"}
