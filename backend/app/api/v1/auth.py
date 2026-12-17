"""Endpoints de autenticación."""
from fastapi import APIRouter, Request, Response, status

from app.api.deps import DbSession
from app.core.config import settings
from app.core.exceptions import UnauthorizedError
from app.core.rate_limit import limiter
from app.schemas.auth import (
    ChangePasswordRequest, ForgotPasswordRequest, LoginRequest,
    RegisterRequest, ResetPasswordRequest, TokenResponse,
)
from app.schemas.common import MessageResponse
from app.schemas.user import UserPublic
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])


def _set_refresh_cookie(response: Response, raw_refresh: str) -> None:
    response.set_cookie(
        key="refresh_token",
        value=raw_refresh,
        httponly=True,
        secure=settings.ENVIRONMENT == "production",
        samesite="strict",
        max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 3600,
        path="/",
    )


@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
@limiter.limit(settings.RATE_LIMIT_REGISTER)
def register(request: Request, payload: RegisterRequest, db: DbSession):
    return auth_service.register_user(
        db, username=payload.username, email=payload.email,
        password=payload.password, first_name=payload.first_name,
        last_name=payload.last_name,
    )


@router.post("/login", response_model=TokenResponse)
@limiter.limit(settings.RATE_LIMIT_LOGIN)
def login(request: Request, payload: LoginRequest, db: DbSession, response: Response):
    user = auth_service.authenticate(db, email=payload.email, password=payload.password)
    access, raw_refresh, expires_in = auth_service.issue_tokens(
        db, user,
        user_agent=request.headers.get("user-agent"),
        ip=request.client.host if request.client else None,
    )
    _set_refresh_cookie(response, raw_refresh)
    return TokenResponse(access_token=access, expires_in=expires_in)


@router.post("/refresh", response_model=TokenResponse)
def refresh(request: Request, db: DbSession, response: Response):
    raw = request.cookies.get("refresh_token")
    if not raw:
        raise UnauthorizedError("Refresh token no provisto")
    user, access, new_refresh, expires_in = auth_service.rotate_refresh_token(db, raw)
    _set_refresh_cookie(response, new_refresh)
    return TokenResponse(access_token=access, expires_in=expires_in)


@router.post("/logout", response_model=MessageResponse)
def logout(request: Request, db: DbSession, response: Response):
    raw = request.cookies.get("refresh_token")
    if raw:
        auth_service.revoke_refresh_token(db, raw)
    response.delete_cookie("refresh_token", path="/")
    return MessageResponse(message="Sesión cerrada")


@router.post("/forgot-password", response_model=MessageResponse)
def forgot_password(payload: ForgotPasswordRequest, db: DbSession):
    auth_service.request_password_reset(db, payload.email)
    return MessageResponse(message="Si el email existe, se enviaron instrucciones")


@router.post("/reset-password", response_model=MessageResponse)
def reset_password(payload: ResetPasswordRequest, db: DbSession):
    auth_service.reset_password(db, payload.token, payload.new_password)
    return MessageResponse(message="Contraseña actualizada")
