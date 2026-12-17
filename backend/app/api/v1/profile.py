"""Endpoints del perfil del usuario autenticado."""
from fastapi import APIRouter

from app.api.deps import CurrentUser, DbSession
from app.core.exceptions import ConflictError
from app.schemas.auth import ChangePasswordRequest
from app.schemas.common import MessageResponse
from app.schemas.user import UserPublic, UserUpdateMe
from app.services import auth_service, download_service

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("", response_model=UserPublic)
def get_profile(user: CurrentUser):
    return UserPublic(
        id=user.id, username=user.username, email=user.email,
        first_name=user.first_name, last_name=user.last_name,
        avatar_path=user.avatar_path,
        role=user.role.name if user.role else None,
        is_active=user.is_active, is_email_verified=user.is_email_verified,
        storage_used_bytes=user.storage_used_bytes,
        created_at=user.created_at, last_login_at=user.last_login_at,
    )


@router.patch("", response_model=UserPublic)
def update_profile(payload: UserUpdateMe, user: CurrentUser, db: DbSession):
    if payload.email and payload.email.lower() != user.email:
        existing = db.query(type(user)).filter(
            type(user).email == payload.email.lower(), type(user).id != user.id
        ).first()
        if existing:
            raise ConflictError("Email ya registrado")
        user.email = payload.email.lower()
    if payload.first_name is not None:
        user.first_name = payload.first_name
    if payload.last_name is not None:
        user.last_name = payload.last_name
    db.commit()
    db.refresh(user)
    return UserPublic(
        id=user.id, username=user.username, email=user.email,
        first_name=user.first_name, last_name=user.last_name,
        avatar_path=user.avatar_path,
        role=user.role.name if user.role else None,
        is_active=user.is_active, is_email_verified=user.is_email_verified,
        storage_used_bytes=user.storage_used_bytes,
        created_at=user.created_at, last_login_at=user.last_login_at,
    )


@router.post("/change-password", response_model=MessageResponse)
def change_password(payload: ChangePasswordRequest, user: CurrentUser, db: DbSession):
    auth_service.change_password(db, user, payload.current_password, payload.new_password)
    return MessageResponse(message="Contraseña actualizada")


@router.get("/downloads")
def my_downloads(user: CurrentUser, db: DbSession, page: int = 1, page_size: int = 20):
    items, total = download_service.list_user_downloads(db, user.id, page=page, page_size=page_size)
    return {
        "items": [
            {
                "id": d.id,
                "resource_id": d.resource_id,
                "resource_title": d.resource.title if getattr(d, "resource", None) else None,
                "downloaded_at": d.downloaded_at.isoformat(),
                "result": d.result,
            }
            for d in items
        ],
        "total": total, "page": page, "page_size": page_size,
        "pages": (total + page_size - 1) // page_size,
    }
