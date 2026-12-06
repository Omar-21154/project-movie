from schemas import UserCreate
from sqlmodel import Session, select
from models import User
from fastapi import HTTPException
from security import hash_password, verify_password, create_access_token


def register_user(user_data: UserCreate, session: Session):
    email = user_data.email.strip().lower()

    user_exists = session.exec(
        select(User).where(User.email == email)
    ).first()

    if user_exists:
        raise HTTPException(
            status_code=409,
            detail="User already registered!"
        )

    password_hash = hash_password(user_data.password)

    new_user = User(
        email=email,
        hashed_password=password_hash
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user


def login_user(email: str, password: str, session: Session):
    email = email.strip().lower()

    user_exists = session.exec(
        select(User).where(User.email == email)
    ).first()

    if not user_exists:
        raise HTTPException(
            status_code=404,
            detail="User not found!"
        )

    if not verify_password(password, user_exists.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Email or password invalid!"
        )

    access_token = create_access_token(
        user_exists.id
    )

    return access_token