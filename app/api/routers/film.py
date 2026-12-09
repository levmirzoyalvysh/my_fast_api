from fastapi import APIRouter, Depends
from uuid import UUID

from app.services.film import FilmService
from app.api.dependencies import get_film_service
from app.schemas.films import FilmCreateSchema, FilmUpdateSchema
from app.core.categories import CATEGORIES
from app.metrics import FILM_ENDPOINT_REQUESTS

router = APIRouter()


@router.get("/film_categories")
def read_categories():
    return CATEGORIES
   

@router.get("/films")
def list_films(film_service: FilmService = Depends(get_film_service)):
    FILM_ENDPOINT_REQUESTS.labels(endpoint="/films").inc()
    return film_service.get_all_films()
    
    
@router.get("/films/category/{category}")
def list_by_category(category: str, film_service: FilmService = Depends(get_film_service)):
    return film_service.get_films_by_category(category)

    
@router.post("/films")
def add_film(payload: FilmCreateSchema, film_service: FilmService = Depends(get_film_service)):
    return film_service.add_film(payload)

        
@router.patch("/films/{id}")
def update_film(id: UUID, payload: FilmUpdateSchema, film_service: FilmService = Depends(get_film_service)):
    return film_service.update_film(id,payload)

    
@router.delete("/films/{id}")
def delete_film(id: UUID, film_service: FilmService = Depends(get_film_service)):
    return film_service.delete_film(id=id)

