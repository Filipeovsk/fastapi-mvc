from fastapi import APIRouter, Depends, HTTPException
from app.controllers import UserController
from app.models import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserResponse, status_code=201)
def create_user(payload: UserCreate) -> UserResponse:
    return UserController.create_user(payload.name, payload.email)


@router.get("/", response_model=list[UserResponse])
def get_users() -> list[UserResponse]:
    return UserController.get_users()


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int) -> UserResponse:
    return UserController.get_user(user_id)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, payload: UserCreate) -> UserResponse:
    return UserController.update_user(user_id, payload.name, payload.email)


@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int) -> None:
    success = UserController.delete_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")