from typing import Annotated
from fastapi import Depends

from app.services.task import TaskService
from app.core.uow import UnitOfWork
from app.core.database import async_session_maker

TaskServiceDep = Annotated[
    TaskService, Depends(lambda: TaskService(UnitOfWork(async_session_maker)))
]
