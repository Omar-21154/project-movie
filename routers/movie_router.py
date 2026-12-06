from typing import Annotated

from fastapi import APIRouter, Depends, Query

from dependencies import CurrentUser, SessionDep, get_current_user
from schemas import MovieCreate, MoviePublic, MovieUpdate
from services import movie_service

router = APIRouter(prefix="/movies", tags=["Movie"], dependencies=[Depends(get_current_user)])

@router.get("/", response_model=list[MoviePublic])
def get_all_movies(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    title: str | None = None,
    author: str | None = None,
    genre: str | None = None,
    year: Annotated[int | None, Query(ge=0)] = None,
    min_rating: Annotated[float | None, Query(ge=0, le=5)] = None,
):
    return movie_service.get_movie_all(
        session=session,
        offset=offset,
        limit=limit,
        title=title,
        author=author,
        genre=genre,
        year=year,
        min_rating=min_rating,
    )


@router.get("/{movie_id}", response_model=MoviePublic)
def get_movie_by_id(movie_id: int, session: SessionDep):
    return movie_service.get_movie_by_id(movie_id, session)


@router.post("/", response_model=MoviePublic, status_code=201)
def create_movie(movie_data: MovieCreate, current_user: CurrentUser, session: SessionDep):
    return movie_service.create_movie(movie_data, session, current_user)


@router.put("/{movie_id}", response_model=MoviePublic)
def update_movie_by_id(
    movie_id: int,
    movie_data: MovieUpdate,
    current_user: CurrentUser,
    session: SessionDep,
):
    return movie_service.update_movie(movie_id, movie_data, session, current_user)


@router.delete("/{movie_id}")
def delete_movie_by_id(movie_id: int, current_user: CurrentUser, session: SessionDep):
    return movie_service.delete_movie(movie_id, session, current_user)