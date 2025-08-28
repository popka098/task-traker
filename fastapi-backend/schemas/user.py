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
    password : str

class UserUpdate(UserCreate):
    ...

class UserRead(SQLModel):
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
    id : int
    is_staff : bool
    is_admin : bool
    is_active : bool

class UserLogin(SQLModel):
    username : str = Field(
        min_length=3,
        max_length=255,
        unique=True
    )
    password : str

