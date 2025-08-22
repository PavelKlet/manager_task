from uuid import UUID
from typing import Optional
from app.api.schemas import TaskCreate, TaskUpdate, TaskOut
from app.repositories.task import TaskRepository
from app.core.uow import UnitOfWork
from app.utils.other import filter_none_values


class TaskService:
    """Service class for managing tasks via UnitOfWork and TaskRepository."""

    def __init__(self, uow: UnitOfWork):
        """
        Initializes the TaskService with a UnitOfWork instance.

        Args:
            uow (UnitOfWork): UnitOfWork instance for managing repositories and transactions.
        """
        self.uow = uow
        self.uow.set_repository("task", TaskRepository)

    async def create_task(self, data: TaskCreate) -> TaskOut:
        """
        Creates a new task.

        Args:
            data (TaskCreate): Pydantic schema containing the task data.

        Returns:
            TaskOut: Pydantic schema of the created task.
        """
        async with self.uow:
            task_data = data.model_dump()
            task = await self.uow.task.add_one(task_data)
            return TaskOut.model_validate(task)

    async def get_task(self, task_id: UUID) -> Optional[TaskOut]:
        """
        Retrieves a task by its UUID.

        Args:
            task_id (UUID): Unique identifier of the task.

        Returns:
            Optional[TaskOut]: Pydantic schema of the task if found, otherwise None.
        """
        async with self.uow:
            task = await self.uow.task.get_by_id(task_id)
            return TaskOut.model_validate(task) if task else None

    async def list_tasks(self) -> list[TaskOut]:
        """
        Retrieves a list of all tasks.

        Returns:
            list[TaskOut]: List of Pydantic schemas representing all tasks.
        """
        async with self.uow:
            tasks = await self.uow.task.get_list()
            return [TaskOut.model_validate(t) for t in tasks]

    async def update_task(self, task_id: UUID, data: TaskUpdate) -> Optional[TaskOut]:
        """
        Updates an existing task.

        Args:
            task_id (UUID): Unique identifier of the task to update.
            data (TaskUpdate): Pydantic schema with updated task fields. Fields with None are ignored.

        Returns:
            Optional[TaskOut]: Updated Pydantic schema if task exists, otherwise None.
        """
        async with self.uow:
            task = await self.uow.task.get_by_id_for_update(task_id)
            if not task:
                return None
            updated_data = filter_none_values(data.model_dump())
            task = await self.uow.task.update(task, updated_data)
            return TaskOut.model_validate(task)

    async def delete_task(self, task_id: UUID) -> bool:
        """
        Deletes a task by its UUID.

        Args:
            task_id (UUID): Unique identifier of the task to delete.

        Returns:
            bool: True if the task was deleted successfully, False if the task was not found.
        """
        async with self.uow:
            task = await self.uow.task.get_by_id(task_id)
            if not task:
                return False
            await self.uow.task.delete(task)
            return True

