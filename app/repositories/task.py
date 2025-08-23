from sqlalchemy import select
from app.models.task import Task
from app.repositories.base import SQLAlchemyRepository


class TaskRepository(SQLAlchemyRepository):
    model = Task

    async def get_list(self) -> list[Task]:
        stmt = select(self.model)
        result = await self.session.execute(stmt)
        return result.scalars().all()
