from fastapi import HTTPException
from app.models import UserCreate, UserResponse

# In-memory "database"
users_db = []
current_id = 1


class UserController:
    @staticmethod
    def create_user(name: str, email: str) -> UserResponse:
        global current_id
        user_in = UserCreate(name=name, email=email)
        new_user = UserResponse(id=current_id, **user_in.model_dump())
        current_id += 1
        users_db.append(new_user)
        return new_user

    @staticmethod
    def get_users() -> list[UserResponse]:
        return users_db

    @staticmethod
    def get_user(user_id: int) -> UserResponse:
        for user in users_db:
            if user.id == user_id:
                return user
        raise HTTPException(status_code=404, detail="User not found")

    @staticmethod
    def update_user(user_id: int, name: str, email: str) -> UserResponse:
        for user in users_db:
            if user.id == user_id:
                user.name = name
                user.email = email
                return user
        raise HTTPException(status_code=404, detail="User not found")

    @staticmethod
    def delete_user(user_id: int) -> bool:
        for i, user in enumerate(users_db):
            if user.id == user_id:
                users_db.pop(i)
                return True
        return False