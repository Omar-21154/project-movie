from sqlmodel import SQLModel, Field

class UserCreate(SQLModel):
    email: str = Field(min_length=5, max_length=256)
    password: str = Field(min_length=8, max_length=128)

class UserPublic(SQLModel):
    id: int
    email: str

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"

class MovieCreate(SQLModel):
    title: str = Field(min_length=1, max_length=100)
    author: str
    year: int = Field(ge=0)
    genre: str
    rating: float = Field(ge=0, le=5)

class MovieUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    author: str | None = Field(default=None)
    year: int | None = Field(default=None, ge=0)
    genre: str | None = Field(default=None)
    rating: float | None = Field(default=None, ge=0, le=5)

class MoviePublic(SQLModel):
    id: int
    title: str
    author: str
    year: int
    genre: str
    rating: float
    owner_id: int