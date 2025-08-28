from sqlmodel import SQLModel, Field
from pydantic import EmailStr, BaseModel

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

class UserRead(BaseModel):
    id : int
    username : str
    name : str
    email : EmailStr
    is_staff : bool
    is_admin : bool
    is_active : bool

    class Config:
        from_attributes = True

class UserLogin(SQLModel):
    username : str = Field(
        min_length=3,
        max_length=255,
        unique=True
    )
    password : str

