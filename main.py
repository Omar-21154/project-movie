from fastapi import FastAPI
from sqlmodel import SQLModel
from database import engine
from contextlib import asynccontextmanager
from routers import movie_router, auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(docs_url="/docs", lifespan=lifespan)

app.include_router(auth_router.router)
app.include_router(movie_router.router)


