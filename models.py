from pydantic import BaseModel, Field, ConfigDict


class Task(BaseModel):
    model_config = ConfigDict(from_attributes=True)  # ← добавить, чтобы FastAPI мог сериализовать TaskORM в Task
    id: str
    title: str
    completed: bool

class AddTask(BaseModel):
    title: str = Field(min_length=1)

class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None