from fastapi import APIRouter

from schemas.task import TaskCreate, TaskResponse
from services.task_service import create_task as create_task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/")
def get_tasks():
    return {"message": "All tasks"}


@router.get("/{task_id}")
def get_task(task_id: int):
    return {"task_id": task_id}

@router.post("/", response_model=TaskResponse, status_code=201)
def create_task_endpoint(task: TaskCreate):
    return create_task_service(task)