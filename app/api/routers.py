from fastapi import APIRouter, HTTPException, Response, status
from uuid import UUID
from typing import List
from app.api.schemas import TaskCreate, TaskUpdate, TaskOut
from app.api.dependencies import TaskServiceDep

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post(
    "/create",
    response_model=TaskOut,
    summary="Create a task",
    description="Creates a new task with the specified title and description.",
)
async def create_task(data: TaskCreate, task_service: TaskServiceDep):
    return await task_service.create_task(data)


@router.get(
    "/get/list",
    response_model=List[TaskOut],
    summary="List all tasks",
    description="Returns a list of all tasks.",
)
async def list_tasks(task_service: TaskServiceDep):
    return await task_service.list_tasks()


@router.get(
    "/get/{task_id}",
    response_model=TaskOut,
    summary="Get task by ID",
    description="Returns a task by its UUID. If the task does not exist, returns 404.",
    responses={404: {"description": "Task not found"}},
)
async def get_task(task_id: UUID, task_service: TaskServiceDep):
    task = await task_service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put(
    "/update/{task_id}",
    response_model=TaskOut,
    summary="Update a task",
    description="Updates an existing task by UUID. If the task does not exist, returns 404.",
    responses={404: {"description": "Task not found"}},
)
async def update_task(task_id: UUID, data: TaskUpdate, task_service: TaskServiceDep):
    task = await task_service.update_task(task_id, data)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete(
    "/delete/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Deletes a task by UUID. If the task does not exist, returns 404.",
    responses={404: {"description": "Task not found"}},
)
async def delete_task(task_id: UUID, task_service: TaskServiceDep):
    success = await task_service.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
