from fastapi import APIRouter
from schemas.user import UserCreate, UserResponse
from schemas.auth import LoginRequest, TokenResponse
from services.auth_service import register_user, login_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse, status_code=201)
def register(user_data: UserCreate):
    return register_user(user_data)


@router.post("/login", response_model=TokenResponse)
def login(login_data: LoginRequest):
    return login_user(login_data.email, login_data.password)