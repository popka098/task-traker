from sqlmodel import SQLModel, Field
from pydantic import EmailStr

class UserCreate(SQLModel):
    name : str = Field(
        min_length=3,
        max_length=255,
        index=True
    )
    username : str = Field(
        min_length=3,
        max_length=255,
        unique=True
    )
    email : EmailStr = Field(unique=True)

class UserUpdate(UserCreate):
    ...

class UserRead(UserCreate):
    id : int
    is_staff : bool
    is_admin : bool

