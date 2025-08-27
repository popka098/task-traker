from sqlmodel import SQLModel, Field


class GlobalTaskCreate(SQLModel):
    name : str = Field(min_length=3, max_length=255, index=True)
    desc : str = Field(max_length=2048)
    resp_id : int | None = Field(default=None, foreign_key="user.id")

class GlobalTaskUpdate(GlobalTaskCreate):
    ...

class GlobalTaskRead(GlobalTaskCreate):
    id : int
    is_completed : bool