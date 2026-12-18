"""Endpoints de la lista de precios de trabajos."""
from fastapi import APIRouter, Request, status

from app.api.deps import AdminUser, DbSession
from app.schemas.common import MessageResponse
from app.schemas.pricing import (
    PricingAdjust,
    PricingAdjustOut,
    PricingItemCreate,
    PricingItemOut,
    PricingItemUpdate,
)
from app.services import audit_service, pricing_service

router = APIRouter(prefix="/pricing", tags=["pricing"])
admin_router = APIRouter(prefix="/admin/pricing", tags=["admin"])


@router.get("", response_model=list[PricingItemOut])
def list_pricing(db: DbSession):
    """Lista pública de tarifas, en el orden definido por administración."""
    return pricing_service.list_items(db)


@admin_router.get("", response_model=list[PricingItemOut])
def admin_list_pricing(db: DbSession, _: AdminUser):
    return pricing_service.list_items(db, include_inactive=True)


@admin_router.post("", response_model=PricingItemOut, status_code=status.HTTP_201_CREATED)
def create_pricing_item(payload: PricingItemCreate, db: DbSession, admin: AdminUser, request: Request):
    item = pricing_service.create_item(db, **payload.model_dump())
    audit_service.log_action(
        db, user_id=admin.id, action="PRICING_CREATE", entity_type="pricing_item",
        entity_id=item.id, details={"name": item.name}, ip_address=request.client.host if request.client else None,
    )
    db.commit()
    return item


@admin_router.post("/adjust", response_model=PricingAdjustOut)
def adjust_pricing(payload: PricingAdjust, db: DbSession, admin: AdminUser, request: Request):
    """Ajuste masivo: aplica un porcentaje a todas las tarifas de un solo toque."""
    updated = pricing_service.adjust_all(
        db, percent=payload.percent, round_to=payload.round_to
    )
    audit_service.log_action(
        db, user_id=admin.id, action="PRICING_ADJUST", entity_type="pricing_item",
        details={"percent": payload.percent, "round_to": payload.round_to, "updated": updated},
        ip_address=request.client.host if request.client else None,
    )
    db.commit()
    return PricingAdjustOut(updated=updated, percent=payload.percent, round_to=payload.round_to)


@admin_router.patch("/{item_id}", response_model=PricingItemOut)
def update_pricing_item(
    item_id: int, payload: PricingItemUpdate, db: DbSession, admin: AdminUser, request: Request
):
    item = pricing_service.get_item(db, item_id)
    updated = pricing_service.update_item(
        db, item, **payload.model_dump(exclude_unset=True)
    )
    audit_service.log_action(
        db, user_id=admin.id, action="PRICING_UPDATE", entity_type="pricing_item",
        entity_id=item.id, details={"name": updated.name},
        ip_address=request.client.host if request.client else None,
    )
    db.commit()
    return updated


@admin_router.delete("/{item_id}", response_model=MessageResponse)
def delete_pricing_item(item_id: int, db: DbSession, admin: AdminUser, request: Request):
    item = pricing_service.get_item(db, item_id)
    pricing_service.delete_item(db, item)
    audit_service.log_action(
        db, user_id=admin.id, action="PRICING_DELETE", entity_type="pricing_item",
        entity_id=item_id, details={"name": item.name},
        ip_address=request.client.host if request.client else None,
    )
    db.commit()
    return MessageResponse(message="Tarifa eliminada")
