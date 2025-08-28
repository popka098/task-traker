import select
from fastapi import APIRouter, Depends, HTTPException

from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlmodel import Session, select
from db.database import get_session
from models.user import User
from schemas.user import UserCreate, UserRead, UserLogin

from core.security import create_access_token, hash_password, verify_password
from typing import Annotated

SessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter(prefix="/api/auth", tags=["Auth"])

@router.post("/register", response_model=UserRead)
def register(user: UserCreate, session: SessionDep) -> UserRead:
    db_user = session.exec(
        select(User).where(User.username == user.username)
    ).first()
    if db_user:
        raise HTTPException(400, detail="Username already registered")

    hashed = hash_password(user.password)

    new_user = User.model_validate(
        user,
        update={"hashed_password": hashed}
    )
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

@router.post("/login")
def login(session: SessionDep,
        form_data: OAuth2PasswordRequestForm = Depends()
) -> dict:
    db_user = session.exec(
        select(User).where(User.username == form_data.username)
    ).first()
    if not db_user or not verify_password(form_data.password, db_user.hashed_password):
        raise HTTPException(401, detail="Invalid credentials")

    token = create_access_token(
        {"sub": str(db_user.id)}
    )
    return {"access_token": token, "token_type": "bearer"}