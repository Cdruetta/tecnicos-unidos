"""Endpoints de administración de usuarios (solo ADMIN)."""
from fastapi import APIRouter, status

from app.api.deps import AdminUser, DbSession
from app.schemas.common import MessageResponse
from app.schemas.user import AdminPasswordReset, UserCreateAdmin, UserPublic, UserUpdateAdmin
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


def _ser(u):
    return {
        "id": u.id, "username": u.username, "email": u.email,
        "first_name": u.first_name, "last_name": u.last_name,
        "role": u.role.name if u.role else None,
        "is_active": u.is_active,
        "created_at": u.created_at.isoformat() if u.created_at else None,
    }


@router.get("")
def list_users(db: DbSession, _: AdminUser, page: int = 1, page_size: int = 20, search: str | None = None):
    items, total = user_service.list_users(db, page=page, page_size=page_size, search=search)
    return {
        "items": [_ser(u) for u in items],
        "total": total, "page": page, "page_size": page_size,
        "pages": (total + page_size - 1) // page_size,
    }


@router.post("", status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreateAdmin, db: DbSession, _: AdminUser):
    u = user_service.create_user_admin(
        db, username=payload.username, email=payload.email, password=payload.password,
        role_name=payload.role, first_name=payload.first_name, last_name=payload.last_name,
    )
    return _ser(u)


@router.get("/{user_id}")
def get_user(user_id: int, db: DbSession, _: AdminUser):
    return _ser(user_service.get_user(db, user_id))


@router.patch("/{user_id}")
def update_user(user_id: int, payload: UserUpdateAdmin, db: DbSession, _: AdminUser):
    u = user_service.get_user(db, user_id)
    u = user_service.update_user_admin(db, u, **payload.model_dump(exclude_unset=True))
    return _ser(u)


@router.delete("/{user_id}", response_model=MessageResponse)
def delete_user(user_id: int, db: DbSession, _: AdminUser):
    u = user_service.get_user(db, user_id)
    user_service.delete_user(db, u)
    return MessageResponse(message="Usuario eliminado")


@router.post("/{user_id}/activate")
def activate(user_id: int, db: DbSession, _: AdminUser):
    u = user_service.set_active(db, user_service.get_user(db, user_id), True)
    return _ser(u)


@router.post("/{user_id}/deactivate")
def deactivate(user_id: int, db: DbSession, _: AdminUser):
    u = user_service.set_active(db, user_service.get_user(db, user_id), False)
    return _ser(u)


@router.post("/{user_id}/reset-password", response_model=MessageResponse)
def admin_reset_password(user_id: int, payload: AdminPasswordReset, db: DbSession, _: AdminUser):
    u = user_service.get_user(db, user_id)
    user_service.reset_user_password(db, u, payload.new_password)
    return MessageResponse(message="Contraseña restablecida")
