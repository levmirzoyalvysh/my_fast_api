

from fastapi import Depends

from app.db.session import get_db
from app.services.film import FilmService


def get_film_service(db: FilmService = Depends(get_db)):
    return FilmService(db)



