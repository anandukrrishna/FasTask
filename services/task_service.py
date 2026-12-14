from datetime import datetime, timezone

from storage import tasks as task_storage


def create_task(task_data):
    task_id = task_storage.next_task_id
    new_task = task_data.model_dump()
    
    new_task["id"] = task_id
    new_task["created_at"] = datetime.now(timezone.utc)
    
    task_storage.tasks[task_id] = new_task
    task_storage.next_task_id += 1
    return new_task

def get_all_tasks(skip=0, limit=10, status=None, sort_by="created_at", order="desc"):
    tasks = list(task_storage.tasks.values())

    if status:
        tasks = [task for task in tasks if task["status"] == status]

    if sort_by in ["created_at", "due_date"]:
        tasks.sort(
            key=lambda task: (
                task[sort_by] is None,
                task[sort_by]
            ),
            reverse=(order == "desc")
        )

    return tasks[skip:skip + limit]
    

def get_task_by_id(task_id):
    return task_storage.tasks.get(task_id)

def update_task(task_id, task_data):
    existing_task = task_storage.tasks.get(task_id)

    if existing_task is None:
        return None

    update_data = task_data.model_dump(exclude_unset=True)

    existing_task.update(update_data)

    return existing_task


def delete_task(task_id):
    deleted_task = task_storage.tasks.pop(task_id, None)
    return deleted_task

def replace_task(task_id, task_data):
    existing_task = task_storage.tasks.get(task_id)

    if existing_task is None:
        return None

    updated_data = task_data.model_dump()

    existing_task.update(updated_data)

    return existing_task