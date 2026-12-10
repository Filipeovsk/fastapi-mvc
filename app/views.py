from fastapi import Request
from fastapi.templating import Jinja2Templates
from app.models import UserResponse

templates = Jinja2Templates(directory="app/templates")


def user_card_html(user: UserResponse, request: Request) -> str:
    """Render a user card using Jinja2 template."""
    return templates.TemplateResponse(
        "user_card.html",
        {"request": request, "user": user},
    )


def success_response(message: str, data: dict | None = None) -> dict:
    """Standard success response format."""
    return {"success": True, "message": message, "data": data}


def error_response(message: str, status_code: int = 400) -> dict:
    """Standard error response format."""
    return {"success": False, "message": message}