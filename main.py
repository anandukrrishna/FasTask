from fastapi import FastAPI

from routers.auth import router as auth_router
from routers.tasks import router as task_router
from routers.users import router as user_router

app = FastAPI(
    title="Task Management API",
    description="A Rest API for Managing personal Tasks",
    version="1.0.0",
)

app.include_router(auth_router,prefix="/api/v1")
app.include_router(task_router, prefix="/api/v1")
app.include_router(user_router,prefix="/api/v1")



@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
