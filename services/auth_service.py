from fastapi import HTTPException

from core.security import create_access_token, hash_password, verify_password
from storage import users as user_storage


def register_user(user_data):
    global next_user_id

    for user in user_storage.users.values():
        if user["email"] == user_data.email.lower():
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    new_user = {
        "id": user_storage.next_user_id,
        "email": user_data.email.lower(),
        "hashed_password": hash_password(user_data.password)
    }

    user_storage.users[user_storage.next_user_id] = new_user
    user_storage.next_user_id += 1

    return {
        "id": new_user["id"],
        "email": new_user["email"]
    }


def login_user(email: str, password: str):
    user = next(
        (
            user for user in user_storage.users.values()
            if user["email"] == email.lower()
        ),
        None
    )

    if user is None or not verify_password(
        password, user["hashed_password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = create_access_token(user["id"])

    return {
        "access_token": token,
        "token_type": "bearer"
    }