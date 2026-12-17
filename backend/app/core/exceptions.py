"""Excepciones de dominio."""
from fastapi import HTTPException, status


class AppError(HTTPException):
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)


class NotFoundError(AppError):
    def __init__(self, detail: str = "Recurso no encontrado"):
        super().__init__(detail, status.HTTP_404_NOT_FOUND)


class ForbiddenError(AppError):
    def __init__(self, detail: str = "No tenés permiso para esta acción"):
        super().__init__(detail, status.HTTP_403_FORBIDDEN)


class ConflictError(AppError):
    def __init__(self, detail: str = "Conflicto con el estado actual"):
        super().__init__(detail, status.HTTP_409_CONFLICT)


class UnauthorizedError(AppError):
    def __init__(self, detail: str = "No autenticado"):
        super().__init__(detail, status.HTTP_401_UNAUTHORIZED)
