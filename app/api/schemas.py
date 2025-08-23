from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from app.core.enums import TaskStatus


class TaskBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class TaskCreate(TaskBase):
    title: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=255)


class TaskUpdate(TaskBase):
    title: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = Field(None, max_length=255)
    status: TaskStatus | None = None


class TaskOut(TaskBase):
    id: UUID
    title: str
    description: str | None
    status: TaskStatus
