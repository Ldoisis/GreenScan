from fastapi import APIRouter

from .analyze import router as analyze_router
from .reports import router as reports_router

api_router = APIRouter(prefix="/api")
api_router.include_router(analyze_router)
api_router.include_router(reports_router)

__all__ = ["api_router"]
