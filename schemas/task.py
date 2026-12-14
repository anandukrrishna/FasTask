from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: str = Field(default="todo")
    due_date : datetime | None = None

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        allowed_statuses = ["todo", "in_progress", "done"]

        if value not in allowed_statuses:
            raise ValueError("Invalid task status")
        return value


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: str
    created_at: datetime
    due_date : datetime | None


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: str | None = Field(default=None, max_length=100)
    due_date: datetime | None = None

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        allowed_statuses = ["todo", "in_progress", "done"]
        
        if value is None:
            return value

        if value not in allowed_statuses:
            raise ValueError("Invalid task status")
        return value

class TaskPut(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: str = Field(default="todo")
    due_date: datetime | None = None

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        allowed_statuses = ["todo", "in_progress", "done"]

        if value not in allowed_statuses:
            raise ValueError("Invalid task status")

        return value