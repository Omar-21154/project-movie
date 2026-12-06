from sqlmodel import SQLModel, Field, Relationship

class User(SQLModel, table= True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=256)
    hashed_password: str
    
    movies: list["Movie"] = Relationship(
        back_populates="owner"
    )

class Movie(SQLModel, table= True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=100)
    author: str
    year: int = Field(ge=0)
    genre: str
    rating: float = Field(ge=0, le=5)

    owner_id: int = Field(foreign_key="user.id")
    owner: User = Relationship(
        back_populates="movies"
    )
