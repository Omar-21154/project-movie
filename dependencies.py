from fastapi.security import OAuth2PasswordBearer
from database import get_session
from typing import Annotated
from sqlmodel import Session
from fastapi import Depends, HTTPException
from models import User
import jwt
from security import SECRET_KEY, ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl= "/auth/login"
)

SessionDep = Annotated[
    Session,
    Depends(get_session)
]

def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)],
        session: SessionDep
) -> User:
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            raise HTTPException(status_code=404, detail="User not found!")

        user_id = int(user_id)
    except (jwt.InvalidTokenError, ValueError):
        raise HTTPException(status_code=401, detail="Invalid or expired token!")

    user = session.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found!")

    return user

CurrentUser = Annotated[User, Depends(get_current_user)]