from typing import List

from sqlmodel import Field, Relationship, SQLModel
from models.task import Task
from models.many_to_many_links.subtask_user_link import SubTaskUserLink


class SubTask(Task, table=True):
    """Модель глобальной задачи

    Args:
        resp (User): ответственный за задачу пользователь.
    """
    # N:M with User
    workers : List["User"] = Relationship( # type: ignore
        back_populates="subtasks",
        link_model=SubTaskUserLink,
    )

    # 1:N with GlobalTask
    global_task_id : int | None = Field(default=None, foreign_key="globaltask.id")
    global_task: "GlobalTask" = Relationship(back_populates="subtasks") # type: ignore

