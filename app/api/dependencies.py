


from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.film import FilmService
from app.services.anime import AnimeService


def get_film_service(db: Session = Depends(get_db)):
    return FilmService(db)

def get_anime_service(db: Session = Depends(get_db)):
    return AnimeService(db)




