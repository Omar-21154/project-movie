from fastapi import APIRouter, Depends
from schemas import UserCreate
from dependencies import SessionDep
from fastapi.security import OAuth2PasswordRequestForm
from services.auth_service import register_user, login_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register(data: UserCreate, session: SessionDep):
    return register_user(data, session)


@router.post("/login")
def login(data : OAuth2PasswordRequestForm = Depends(), session: SessionDep = None):
    return login_user(data.username, data.password, session)
