"""Estadísticas administrativas."""
from datetime import datetime, timedelta, timezone

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.download import Download
from app.models.resource import Resource
from app.models.user import User


def dashboard(db: Session) -> dict:
    now = datetime.now(timezone.utc)
    week_ago = now - timedelta(days=7)
    total_users = db.query(func.count(User.id)).scalar() or 0
    active_users = db.query(func.count(User.id)).filter(User.is_active == True).scalar() or 0
    inactive_users = total_users - active_users
    new_users_week = db.query(func.count(User.id)).filter(User.created_at >= week_ago).scalar() or 0
    total_resources = db.query(func.count(Resource.id)).scalar() or 0
    pending_resources = db.query(func.count(Resource.id)).filter(Resource.status.in_(["PENDIENTE", "EN_ANALISIS"])).scalar() or 0
    published_resources = db.query(func.count(Resource.id)).filter(Resource.status == "PUBLICADO").scalar() or 0
    rejected_resources = db.query(func.count(Resource.id)).filter(Resource.status == "RECHAZADO").scalar() or 0
    total_downloads = db.query(func.count(Download.id)).scalar() or 0
    storage_used = db.query(func.coalesce(func.sum(Resource.size_bytes), 0)).scalar() or 0
    top_resources = (
        db.query(Resource)
        .filter(Resource.status == "PUBLICADO")
        .order_by(Resource.download_count.desc())
        .limit(5)
        .all()
    )
    latest_resources = (
        db.query(Resource)
        .filter(Resource.status == "PUBLICADO")
        .order_by(Resource.created_at.desc())
        .limit(5)
        .all()
    )
    latest_users = db.query(User).order_by(User.created_at.desc()).limit(5).all()
    return {
        "users": {"total": total_users, "active": active_users, "inactive": inactive_users, "new_last_week": new_users_week},
        "resources": {"total": total_resources, "published": published_resources, "pending": pending_resources, "rejected": rejected_resources},
        "downloads": {"total": total_downloads},
        "storage": {"used_bytes": int(storage_used)},
        "top_resources": [{"id": r.id, "title": r.title, "downloads": r.download_count} for r in top_resources],
        "latest_resources": [{"id": r.id, "title": r.title, "created_at": r.created_at.isoformat()} for r in latest_resources],
        "latest_users": [{"id": u.id, "username": u.username, "created_at": u.created_at.isoformat()} for u in latest_users],
    }
