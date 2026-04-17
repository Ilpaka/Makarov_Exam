from api.admin import admin_router
from api.auth import auth_router
from api.tasks import tasks_router

__all__ = ["auth_router", "tasks_router", "admin_router"]
