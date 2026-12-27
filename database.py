from models import Task
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from uuid import uuid4

DATABASE_URL = "postgresql+asyncpg://postgres:password@localhost:5432/postgres"
engine = create_async_engine(DATABASE_URL)
SessionLocal = async_sessionmaker(engine)

class Base(DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key=True, default= lambda: str(uuid4()))


# То есть tasks - это лист(список) типа Task, то есть id, title, completed
tasks: list[Task] = []
