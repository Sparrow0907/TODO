from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import select
from uuid import uuid4
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_async_engine(DATABASE_URL)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

class TaskORM(Base):
    __tablename__ = "tasks"
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))
    title: Mapped[str]
    completed: Mapped[bool] = mapped_column(default=False)

# открывает сессию
async def get_db():
    async with SessionLocal() as session:
       yield session 

async def db_get_tasks(db: AsyncSession) -> list[TaskORM]:
    result = await db.execute(select(TaskORM))
    return list(result.scalars().all())
    
async def db_add_task(db: AsyncSession, title: str) -> TaskORM:
    task = TaskORM(title=title)
    db.add(task)
    await db.commit()
    await db.refresh()
    return task

async def db_patch_task(db: AsyncSession, id: str, title: str, completed: bool):
    ...

# То есть tasks - это лист(список) типа Task, то есть id, title, completed
# tasks: list[Task] = []
