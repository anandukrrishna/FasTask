from fastapi import APIRouter, HTTPException

from schemas.task import TaskCreate, TaskPut, TaskResponse, TaskUpdate
from services.task_service import create_task as create_task_service
from services.task_service import delete_task as delete_task_service
from services.task_service import get_all_tasks as get_all_tasks_service
from services.task_service import get_task_by_id as get_task_by_id_service
from services.task_service import replace_task as replace_task_service
from services.task_service import update_task as update_task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/")
def get_tasks(
    skip: int = 0,
    limit: int = 10,
    status: str | None = None,
    sort_by: str = "created_at",
    order: str = "desc"
):
    return get_all_tasks_service(skip, limit, status, sort_by, order)


@router.get("/{task_id}")
def get_task(task_id: int):
    task = get_task_by_id_service(task_id)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.post("/", response_model=TaskResponse, status_code=201)
def create_task_endpoint(task: TaskCreate):
    return create_task_service(task)


@router.patch("/{task_id}")
def update_task_endpoint(task_id: int, task_data: TaskUpdate):
    updated_task = update_task_service(task_id, task_data)

    if updated_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return updated_task


@router.delete("/{task_id}", status_code=204)
def delete_task_endpoint(task_id: int):
    deleted_task = delete_task_service(task_id)

    if deleted_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return None


@router.put("/{task_id}")
def replace_task_endpoint(task_id: int, task_data: TaskPut):
    updated_task = replace_task_service(task_id, task_data)

    if updated_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return updated_task
