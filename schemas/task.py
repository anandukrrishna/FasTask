from pydantic import BaseModel, Field, field_validator
import datetime


@field_validator("status")
@classmethod
def validate_status(cls, value):
    allowed_statuses = ["todo", "in_progress", "done"]
    
    if value not in allowed_statuses:
        raise ValueError("Invalid task status")
    return value

class TaskCreate(BaseModel):
    tittle: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: str = Field(default="todo")

class TaskResponse(BaseModel):
    id : int
    tittle : str
    description : str | None
    status : str
    created_at : datetime
    
class TaskUpdate(BaseModel):
    tittle : str | None = Field(default=None, max_length=100)
    description : str | None = Field(default=None, max_length=500)
    status : str | None = Field(default=None, max_length=100)
    