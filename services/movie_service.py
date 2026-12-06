from fastapi import HTTPException
from sqlmodel import Session, select

from models import Movie, User
from schemas import MovieCreate, MovieUpdate


def get_movie_all(
    session: Session,
    offset: int = 0,
    limit: int = 20,
    title: str | None = None,
    author: str | None = None,
    genre: str | None = None,
    year: int | None = None,
    min_rating: float | None = None,
) -> list[Movie]:
    statement = select(Movie)

    if title:
        statement = statement.where(Movie.title.contains(title))
    if author:
        statement = statement.where(Movie.author.contains(author))
    if genre:
        statement = statement.where(Movie.genre.contains(genre))
    if year is not None:
        statement = statement.where(Movie.year == year)
    if min_rating is not None:
        statement = statement.where(Movie.rating >= min_rating)

    statement = statement.offset(offset).limit(limit)
    return list(session.exec(statement).all())


def get_movie_by_id(movie_id: int, session: Session) -> Movie:
    movie = session.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found!")
    return movie


def create_movie(movie_data: MovieCreate, session: Session, current_user: User) -> Movie:
    if current_user.id is None:
        raise HTTPException(status_code=401, detail="Invalid user!")
    movie = Movie(**movie_data.model_dump(), owner_id=current_user.id)
    session.add(movie)
    session.commit()
    session.refresh(movie)
    return movie


def update_movie(
    movie_id: int,
    movie_data: MovieUpdate,
    session: Session,
    current_user: User,
) -> Movie:
    movie = session.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found!")
    if movie.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can only update your own movies!")

    update_data = movie_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(movie, field, value)

    session.add(movie)
    session.commit()
    session.refresh(movie)
    return movie


def delete_movie(movie_id: int, session: Session, current_user: User) -> dict:
    movie = session.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found!")
    if movie.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can only delete your own movies!")

    session.delete(movie)
    session.commit()
    return {"detail": "Movie deleted successfully!"}
