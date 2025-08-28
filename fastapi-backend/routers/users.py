from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from core.security import decode_access_token

from sqlmodel import Session, select
from db.database import get_session

from models.user import User
from schemas.user import UserCreate, UserUpdate, UserRead

from typing import Annotated

SessionDep = Annotated[Session, Depends(get_session)]
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

router = APIRouter(prefix="/api/users", tags=["Users"])


def get_current_user(session: SessionDep, token: str = Depends(oauth2_scheme)) -> User:
    try:
        payload = decode_access_token(token)
        user_id: int = int(payload.get("sub"))
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.get("/me", response_model=UserRead)
def read_me(current_user: User = Depends(get_current_user)) -> UserRead:
    return UserRead.model_validate(current_user)


@router.get("/", response_model=list[UserRead])
def read_users(session: SessionDep) -> list[UserRead]:
    users = session.exec(select(User)).all()
    return users

@router.get("/{id}", response_model=UserRead)
def read_user(id: int, session: SessionDep) -> UserRead:
    user = session.get(User, id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserRead.model_validate(user)

@router.delete("/{id}")
def delete_user(id: int, session: SessionDep):
    user = session.get(User, id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return {"ok": True}

@router.patch("/{id}")
def update_user(id: int, session: SessionDep, new_user: UserUpdate) -> User:
    user = session.get(User, id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user_data = new_user.model_dump(exclude_unset=True)
    for key, value in user_data.items():
        setattr(user, key, value)

    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@router.get("/username/{username}", response_model=UserRead)
def read_user_by_username(username: str, session: SessionDep) -> UserRead:
    user = session.exec(
        select(User).where(username == User.username)
    ).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user
