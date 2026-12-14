from fastapi import APIRouter, HTTPException

from schemas.task import TaskCreate, TaskResponse
from services.task_service import create_task as create_task_service
from services.task_service import get_all_tasks as get_all_tasks_service
from services.task_service import get_task_by_id as get_task_by_id_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/")
def get_tasks():
    return get_all_tasks_service()


@router.get("/{task_id}")
def get_task(task_id: int):
    task = get_task_by_id_service(task_id)
    
    if task is None :
        raise HTTPException(status_code = 404 ,detail = "Task not found")
    
    return task


@router.post("/", response_model=TaskResponse, status_code=201)
def create_task_endpoint(task: TaskCreate):
    return create_task_service(task)

