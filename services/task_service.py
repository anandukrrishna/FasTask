from datetime import datetime, timezone

from storage import tasks as task_storage


def create_task(task_data, user_id):
    task_id = task_storage.next_task_id
    new_task = task_data.model_dump()

    new_task["id"] = task_id
    new_task["user_id"] = user_id
    new_task["created_at"] = datetime.now(timezone.utc)

    task_storage.tasks[task_id] = new_task
    task_storage.next_task_id += 1

    return new_task


def get_all_tasks(
    user_id, skip=0, limit=10, status=None,
    sort_by="created_at", order="desc"
):
    tasks = [
        task for task in task_storage.tasks.values()
        if task["user_id"] == user_id
    ]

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


def get_task_by_id(task_id, user_id):
    task = task_storage.tasks.get(task_id)

    if task is None or task["user_id"] != user_id:
        return None

    return task


def update_task(task_id, task_data, user_id):
    task = get_task_by_id(task_id, user_id)

    if task is None:
        return None

    task.update(task_data.model_dump(exclude_unset=True))
    return task


def delete_task(task_id, user_id):
    task = get_task_by_id(task_id, user_id)

    if task is None:
        return None

    return task_storage.tasks.pop(task_id)


def replace_task(task_id, task_data, user_id):
    existing_task = get_task_by_id(task_id, user_id)

    if existing_task is None:
        return None

    updated_data = task_data.model_dump()
    updated_data["id"] = task_id
    updated_data["user_id"] = user_id
    updated_data["created_at"] = existing_task["created_at"]

    task_storage.tasks[task_id] = updated_data

    return updated_data