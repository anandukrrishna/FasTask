from datetime import datetime, timezone

from storage import tasks as task_storage


def create_task(task_data):
    task_id = task_storage.next_task_id
    new_task = task_data.model_dump()
    
    new_task["id"] = task_id
    new_task["created_at"] = datetime.now(timezone.utc)
    