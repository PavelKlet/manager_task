from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Enum
from app.core.enums import TaskStatus
from app.core.database import Base


class Task(Base):
    __tablename__ = "tasks"

    title: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus), default=TaskStatus.created
    )
