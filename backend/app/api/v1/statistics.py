"""Endpoints de estadísticas (ADMIN)."""
from fastapi import APIRouter

from app.api.deps import AdminUser, DbSession
from app.services import statistics_service

router = APIRouter(prefix="/statistics", tags=["statistics"])


@router.get("/dashboard")
def dashboard(db: DbSession, _: AdminUser):
    return statistics_service.dashboard(db)
