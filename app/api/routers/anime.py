from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import AnimeService, get_anime_service
from app.core.anime_categories import ANIME_CATEGORIES
from app.metrics import ANIME_ENDPOINT_REQUESTS
from app.schemas.anime import AnimeCreateSchema, AnimeUpdateSchema

router = APIRouter()


@router.get("/anime_categories")
def list_anime_categories():
    return ANIME_CATEGORIES


@router.get("/anime/category/{anime_category}")
def get_anime_by_category(anime_category: str, anime_service: AnimeService = Depends(get_anime_service)):
    return anime_service.get_anime_by_category(anime_category)


@router.get("/anime")
def list_anime(anime_service: AnimeService = Depends(get_anime_service)):
    ANIME_ENDPOINT_REQUESTS.labels(endpoint="/anime").inc()
    return anime_service.get_all_anime()


@router.post("/anime")
def create(payload: AnimeCreateSchema, anime_service: AnimeService = Depends(get_anime_service)):
    return anime_service.create_anime(payload)


@router.patch("/anime/{anime_id}")
def update(anime_id: UUID, payload: AnimeUpdateSchema, anime_service: AnimeService = Depends(get_anime_service)):
    return anime_service.update_anime(anime_id, payload)


@router.delete("/anime/{anime_id}")
def delete(anime_id: UUID, anime_service: AnimeService = Depends(get_anime_service)):
    return anime_service.delete_anime(anime_id)
