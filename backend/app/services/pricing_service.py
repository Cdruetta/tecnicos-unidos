"""Lógica de la lista de precios de trabajos."""
from decimal import Decimal, ROUND_HALF_UP

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.models.pricing_item import PricingItem


def list_items(db: Session, *, include_inactive: bool = False) -> list[PricingItem]:
    q = db.query(PricingItem)
    if not include_inactive:
        q = q.filter(PricingItem.is_active.is_(True))
    return q.order_by(PricingItem.sort_order, PricingItem.id).all()


def get_item(db: Session, item_id: int) -> PricingItem:
    item = db.query(PricingItem).filter(PricingItem.id == item_id).first()
    if not item:
        raise NotFoundError("Ítem de tarifa no encontrado")
    return item


def create_item(db: Session, **fields) -> PricingItem:
    item = PricingItem(**fields)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_item(db: Session, item: PricingItem, **fields) -> PricingItem:
    for key, value in fields.items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


def delete_item(db: Session, item: PricingItem) -> None:
    db.delete(item)
    db.commit()


def adjust_all(db: Session, *, percent: float, round_to: int = 1000) -> int:
    """Aplica un porcentaje a todas las tarifas con precio.

    Las reglas/notas (price=None) no se modifican. El resultado se redondea
    al múltiplo de ``round_to`` más cercano para mantener precios legibles.
    """
    factor = Decimal("1") + Decimal(str(percent)) / Decimal("100")
    step = Decimal(round_to)
    items = db.query(PricingItem).filter(PricingItem.price.is_not(None)).all()
    for item in items:
        raw = Decimal(item.price) * factor
        item.price = int((raw / step).quantize(Decimal("1"), rounding=ROUND_HALF_UP) * step)
    db.commit()
    return len(items)
