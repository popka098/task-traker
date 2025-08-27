from sqlmodel import SQLModel, Field


class SubTaskUpdate(SQLModel):
    name : str = Field(min_length=3, max_length=255, index=True)
    desc : str = Field(max_length=2048)

class SubTaskCreate(SubTaskUpdate):
    global_task_id : int | None = Field(default=None, foreign_key="globaltask.id")

class SubTaskRead(SubTaskCreate):
    id : int
    is_completed : bool