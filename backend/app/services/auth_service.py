"""Lógica de autenticación."""
import logging
import secrets
from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session, joinedload

from app.core.config import settings
from app.core.exceptions import ConflictError, ForbiddenError, UnauthorizedError
from app.core.security import (
    create_access_token,
    generate_refresh_token,
    hash_password,
    hash_refresh_token,
    verify_password,
)
from app.models.refresh_token import RefreshToken
from app.models.role import Role
from app.models.user import User
from app.services.audit_service import log_action
from app.services.email_service import send_password_reset_email

logger = logging.getLogger(__name__)


def _get_role(db: Session, name: str) -> Role:
    role = db.query(Role).filter(Role.name == name).first()
    if not role:
        raise ConflictError(f"Rol {name} no existe. Ejecutá el seed de roles.")
    return role


def register_user(db: Session, *, username: str, email: str, password: str,
                  first_name: str | None = None, last_name: str | None = None) -> User:
    if db.query(User).filter(User.email == email.lower()).first():
        raise ConflictError("Email ya registrado")
    if db.query(User).filter(User.username == username).first():
        raise ConflictError("Usuario ya existe")
    role = _get_role(db, "USER")
    user = User(
        role_id=role.id,
        username=username,
        email=email.lower(),
        password_hash=hash_password(password),
        first_name=first_name,
        last_name=last_name,
        is_active=True,
    )
    db.add(user)
    db.flush()
    log_action(db, user_id=user.id, action="user.register", entity_type="user", entity_id=user.id)
    db.commit()
    db.refresh(user)
    return user


def authenticate(db: Session, *, email: str, password: str) -> User:
    user = (
        db.query(User)
        .options(joinedload(User.role))
        .filter(User.email == email.lower())
        .first()
    )
    if not user:
        raise UnauthorizedError("Credenciales inválidas")
    if not user.is_active:
        raise ForbiddenError("Cuenta desactivada")
    now = datetime.now(timezone.utc)
    if user.locked_until and user.locked_until > now:
        raise ForbiddenError("Cuenta bloqueada temporalmente")
    if not verify_password(password, user.password_hash):
        user.failed_login_attempts += 1
        if user.failed_login_attempts >= settings.MAX_LOGIN_ATTEMPTS:
            user.locked_until = now + timedelta(minutes=settings.LOCKOUT_MINUTES)
            user.failed_login_attempts = 0
            log_action(db, user_id=user.id, action="user.locked", entity_type="user", entity_id=user.id)
        db.commit()
        raise UnauthorizedError("Credenciales inválidas")
    user.failed_login_attempts = 0
    user.locked_until = None
    user.last_login_at = now
    db.commit()
    db.refresh(user)
    return user


def issue_tokens(db: Session, user: User, *, user_agent: str | None = None,
                 ip: str | None = None) -> tuple[str, str, int]:
    access = create_access_token(user.id, user.role.name)
    raw_refresh, refresh_hash = generate_refresh_token()
    expires = datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    db.add(RefreshToken(
        user_id=user.id,
        token_hash=refresh_hash,
        expires_at=expires,
        user_agent=user_agent,
        ip_address=ip,
    ))
    db.commit()
    return access, raw_refresh, settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60


def rotate_refresh_token(db: Session, raw_refresh: str) -> tuple[User, str, str, int]:
    token_hash = hash_refresh_token(raw_refresh)
    rt = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    if not rt or rt.revoked:
        raise UnauthorizedError("Refresh token inválido")
    if rt.expires_at < datetime.now(timezone.utc):
        raise UnauthorizedError("Refresh token expirado")
    user = db.query(User).options(joinedload(User.role)).filter(User.id == rt.user_id).first()
    if not user or not user.is_active:
        raise UnauthorizedError("Usuario inactivo")
    rt.revoked = True
    rt.revoked_at = datetime.now(timezone.utc)
    access, new_refresh, expires_in = issue_tokens(db, user)
    return user, access, new_refresh, expires_in


def revoke_refresh_token(db: Session, raw_refresh: str) -> None:
    token_hash = hash_refresh_token(raw_refresh)
    rt = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    if rt and not rt.revoked:
        rt.revoked = True
        rt.revoked_at = datetime.now(timezone.utc)
        db.commit()


def revoke_all_for_user(db: Session, user_id: int) -> None:
    db.query(RefreshToken).filter(
        RefreshToken.user_id == user_id, RefreshToken.revoked == False
    ).update({"revoked": True, "revoked_at": datetime.now(timezone.utc)})
    db.commit()


def request_password_reset(db: Session, email: str) -> str | None:
    user = db.query(User).filter(User.email == email.lower()).first()
    if not user:
        return None
    token = secrets.token_urlsafe(32)
    user.password_reset_token = hash_refresh_token(token)
    user.password_reset_expires = datetime.now(timezone.utc) + timedelta(hours=1)
    db.commit()
    try:
        send_password_reset_email(to=user.email, token=token)
    except Exception:
        logger.exception("Failed to send password reset email to user_id=%s", user.id)
    return token


def reset_password(db: Session, token: str, new_password: str) -> None:
    token_hash = hash_refresh_token(token)
    user = db.query(User).filter(User.password_reset_token == token_hash).first()
    if not user or not user.password_reset_expires or user.password_reset_expires < datetime.now(timezone.utc):
        raise UnauthorizedError("Token de recuperación inválido o expirado")
    user.password_hash = hash_password(new_password)
    user.password_reset_token = None
    user.password_reset_expires = None
    revoke_all_for_user(db, user.id)
    log_action(db, user_id=user.id, action="user.password_reset", entity_type="user", entity_id=user.id)
    db.commit()


def change_password(db: Session, user: User, current_password: str, new_password: str) -> None:
    if not verify_password(current_password, user.password_hash):
        raise UnauthorizedError("Contraseña actual incorrecta")
    user.password_hash = hash_password(new_password)
    revoke_all_for_user(db, user.id)
    log_action(db, user_id=user.id, action="user.password_change", entity_type="user", entity_id=user.id)
    db.commit()
