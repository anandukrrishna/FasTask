from fastapi import APIRouter

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/")
def get_tasks():
    return {"message": "All tasks"}


@router.get("/{task_id}")
def get_task(task_id: int):
    return {"task_id": task_id}
