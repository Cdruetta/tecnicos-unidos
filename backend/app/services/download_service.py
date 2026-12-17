"""Registro de descargas."""
from sqlalchemy.orm import Session, joinedload

from app.models.download import Download
from app.models.resource import Resource


def record_download(db: Session, *, resource: Resource, user_id: int | None,
                    ip: str | None, user_agent: str | None, result: str = "OK") -> Download:
    d = Download(
        user_id=user_id,
        resource_id=resource.id,
        ip_address=ip,
        user_agent=user_agent,
        result=result,
    )
    db.add(d)
    if result == "OK":
        resource.download_count += 1
    db.commit()
    db.refresh(d)
    return d


def list_user_downloads(db: Session, user_id: int, *, page: int = 1, page_size: int = 20):
    q = db.query(Download).options(joinedload(Download.resource)).filter(Download.user_id == user_id)
    total = q.count()
    items = q.order_by(Download.downloaded_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return items, total
