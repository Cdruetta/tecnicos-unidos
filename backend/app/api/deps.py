"""Dependencias FastAPI: sesión, usuario actual, admin."""
from typing import Annotated

from fastapi import Depends, Header
from sqlalchemy.orm import Session, joinedload

from app.core.database import get_db
from app.core.exceptions import ForbiddenError, UnauthorizedError
from app.core.security import decode_access_token
from app.models.user import User


def get_current_user(
    db: Annotated[Session, Depends(get_db)],
    authorization: Annotated[str | None, Header()] = None,
) -> User:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise UnauthorizedError("Token no provisto")
    token = authorization.split(" ", 1)[1]
    try:
        payload = decode_access_token(token)
    except ValueError:
        raise UnauthorizedError("Token inválido o expirado")
    user = (
        db.query(User)
        .options(joinedload(User.role))
        .filter(User.id == int(payload["sub"]))
        .first()
    )
    if not user or not user.is_active:
        raise UnauthorizedError("Usuario inactivo o inexistente")
    return user


def get_optional_user(
    db: Annotated[Session, Depends(get_db)],
    authorization: Annotated[str | None, Header()] = None,
) -> User | None:
    if not authorization or not authorization.lower().startswith("bearer "):
        return None
    token = authorization.split(" ", 1)[1]
    try:
        payload = decode_access_token(token)
    except ValueError:
        return None
    user = (
        db.query(User)
        .options(joinedload(User.role))
        .filter(User.id == int(payload["sub"]))
        .first()
    )
    if not user or not user.is_active:
        return None
    return user


def require_admin(user: Annotated[User, Depends(get_current_user)]) -> User:
    if user.role.name != "ADMIN":
        raise ForbiddenError("Se requiere rol ADMIN")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
OptionalUser = Annotated[User | None, Depends(get_optional_user)]
AdminUser = Annotated[User, Depends(require_admin)]
DbSession = Annotated[Session, Depends(get_db)]
