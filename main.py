from uuid import uuid4

from fastapi import FastAPI, status, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import tasks
from models import Task, AddTask, TaskUpdate

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

@app.get("/get_task")
def get_tasks() -> list[Task]:
    return tasks

@app.post("/add_task", status_code=status.HTTP_201_CREATED)
def add_task(payload: AddTask) -> Task:
    new_task = Task (id = str(uuid4()), title=payload.title, completed=False)
    tasks.append(new_task)
    return new_task

@app.patch("/tasks/{task_id}")
def update_task(task_id: str, payload: TaskUpdate):
    for t in tasks:
        if t.id == task_id:
            if t.title:
                t.title = payload.title

                # Здесь через такое, потому что False тоже подойдёт и ответ запишется, проверяем, что не пустой
            if t.completed is not None:
                t.completed = payload.completed

            return tasks

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT) #status_code=204)
def delete_taks (task_id: str):
    for t in tasks:
        if t.id == task_id:
            tasks.remove(t)
    raise HTTPException(status_code=404, detail="Task not found")