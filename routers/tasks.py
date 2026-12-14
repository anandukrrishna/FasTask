from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query

from core.dependencies import get_current_user
from schemas.task import TaskCreate, TaskPut, TaskResponse, TaskUpdate
from services.task_service import (
    create_task,
    delete_task,
    get_all_tasks,
    get_task_by_id,
    replace_task,
    update_task,
)

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/")
def get_tasks(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    status: Literal["todo", "in_progress", "done"] | None = None,
    sort_by: Literal["created_at", "due_date"] = "created_at",
    order: Literal["asc", "desc"] = "desc",
    current_user: dict = Depends(get_current_user)
):
    return get_all_tasks(
        current_user["id"], skip, limit, status, sort_by, order
    )


@router.get("/{task_id}")
def get_task(
    task_id: int,
    current_user: dict = Depends(get_current_user)
):
    task = get_task_by_id(task_id, current_user["id"])

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.post("/", response_model=TaskResponse, status_code=201)
def create_task_endpoint(
    task: TaskCreate,
    current_user: dict = Depends(get_current_user)
):
    return create_task(task, current_user["id"])


@router.patch("/{task_id}")
def update_task_endpoint(
    task_id: int,
    task_data: TaskUpdate,
    current_user: dict = Depends(get_current_user)
):
    task = update_task(task_id, task_data, current_user["id"])

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.delete("/{task_id}", status_code=204)
def delete_task_endpoint(
    task_id: int,
    current_user: dict = Depends(get_current_user)
):
    task = delete_task(task_id, current_user["id"])

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return None


@router.put("/{task_id}")
def replace_task_endpoint(
    task_id: int,
    task_data: TaskPut,
    current_user: dict = Depends(get_current_user)
):
    task = replace_task(task_id, task_data, current_user["id"])

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task