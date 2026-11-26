from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.session import engine
from app.models.base import Base
from app.api.routers.film import router as film_router
    


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router=film_router)

categories = ["Боевик", "Комедия", "Драма", "Ужасы", "Фантастика",
    "Фэнтези", "Триллер", "Детектив", "Мелодрама", "Мультфильм"]

