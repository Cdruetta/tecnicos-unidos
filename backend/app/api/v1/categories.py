"""Endpoints de categorías."""
from fastapi import APIRouter, status

from app.api.deps import AdminUser, DbSession
from app.schemas.category import CategoryCreate, CategoryOut, CategoryUpdate
from app.schemas.common import MessageResponse
from app.services import category_service

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryOut])
def list_categories(db: DbSession, parent_only: bool = False):
    return category_service.list_categories(db, parent_only=parent_only)


@router.get("/{category_id}", response_model=CategoryOut)
def get_category(category_id: int, db: DbSession):
    return category_service.get_category(db, category_id)


@router.post("", response_model=CategoryOut, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate, db: DbSession, _: AdminUser):
    return category_service.create_category(db, **payload.model_dump())


@router.patch("/{category_id}", response_model=CategoryOut)
def update_category(category_id: int, payload: CategoryUpdate, db: DbSession, _: AdminUser):
    c = category_service.get_category(db, category_id)
    return category_service.update_category(db, c, **payload.model_dump(exclude_unset=True))


@router.delete("/{category_id}", response_model=MessageResponse)
def delete_category(category_id: int, db: DbSession, _: AdminUser):
    c = category_service.get_category(db, category_id)
    category_service.delete_category(db, c)
    return MessageResponse(message="Categoría eliminada")
