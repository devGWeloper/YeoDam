from app.routers.auth import router as auth_router
from app.routers.users import router as users_router
from app.routers.diaries import router as diaries_router
from app.routers.memories import router as memories_router
from app.routers.ai import router as ai_router

__all__ = [
    "auth_router",
    "users_router",
    "diaries_router",
    "memories_router",
    "ai_router",
]
