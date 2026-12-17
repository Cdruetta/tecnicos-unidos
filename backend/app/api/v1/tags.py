"""Endpoints de etiquetas."""
from fastapi import APIRouter, status

from app.api.deps import AdminUser, DbSession
from app.schemas.common import MessageResponse
from app.schemas.tag import TagCreate, TagOut
from app.services import tag_service

router = APIRouter(prefix="/tags", tags=["tags"])


@router.get("", response_model=list[TagOut])
def list_tags(db: DbSession):
    return tag_service.list_tags(db)


@router.post("", response_model=TagOut, status_code=status.HTTP_201_CREATED)
def create_tag(payload: TagCreate, db: DbSession, _: AdminUser):
    return tag_service.create_tag(db, payload.name)


@router.delete("/{tag_id}", response_model=MessageResponse)
def delete_tag(tag_id: int, db: DbSession, _: AdminUser):
    t = tag_service.get_tag(db, tag_id)
    tag_service.delete_tag(db, t)
    return MessageResponse(message="Etiqueta eliminada")
