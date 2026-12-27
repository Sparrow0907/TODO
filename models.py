from pydantic import BaseModel


class Task(BaseModel):
    id: str
    title: str
    completed: bool

class AddTask(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None