"""Endpoints administrativos: auditoría."""
from fastapi import APIRouter

from app.api.deps import AdminUser, DbSession
from app.models.audit_log import AuditLog
from app.models.user import User

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/audit")
def list_audit(db: DbSession, _: AdminUser, page: int = 1, page_size: int = 50):
    q = db.query(AuditLog).outerjoin(User, AuditLog.user_id == User.id)
    total = q.count()
    rows = (
        q.with_entities(AuditLog, User.username.label("username"))
        .order_by(AuditLog.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return {
        "items": [
            {
                "id": a.id,
                "user_id": a.user_id,
                "username": username,
                "action": a.action,
                "entity_type": a.entity_type,
                "entity_id": a.entity_id,
                "details": a.details,
                "ip_address": a.ip_address,
                "created_at": a.created_at.isoformat(),
            }
            for a, username in rows
        ],
        "total": total, "page": page, "page_size": page_size,
        "pages": (total + page_size - 1) // page_size,
    }
