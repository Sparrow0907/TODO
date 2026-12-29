from uuid import uuid4

from fastapi import FastAPI, status, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine, get_db, db_get_tasks, db_add_task
from models import Task, AddTask, TaskUpdate
from contextlib import asynccontextmanager
from sqlalchemy.ext.asyncio import AsyncSession




@asynccontextmanager
async def lifespan(app: FastAPI):
    # Запуск приложения
    async with engine.begin() as conn:

        await conn.run_sync(Base.metadata.create_all)

    yield

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"] # Если фронт отправит кастомные заголовки (Authorization, Content-Type ...) не забанит браузер
)


@app.get("/get_task", response_model=list[Task])
async def get_tasks(db: AsyncSession = Depends(get_db)):
    return await db_get_tasks(db)

@app.post("/add_task", response_model=Task, status_code=status.HTTP_201_CREATED)
async def add_task(payload: AddTask, db: AsyncSession = Depends(get_db)) -> Task:
    return db_add_task(db, payload.title)
    # new_task = Task (id = str(uuid4()), title=payload.title, completed=False)
    # tasks.append(new_task)
    # return new_task

@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, payload: TaskUpdate):

    for t in tasks:
        if t.id == task_id:
            if payload.title is not None:
                t.title = payload.title
            if payload.completed is not None:
                t.completed = payload.completed
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT) #status_code=204)
def delete_task (task_id: str):
    for t in tasks:
        if t.id == task_id:
            tasks.remove(t)
            return
    raise HTTPException(status_code=404, detail="Task not found")