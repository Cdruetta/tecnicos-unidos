"""Lógica de categorías."""
import re

from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.models.category import Category
from app.models.resource import Resource


def slugify(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", name.lower()).strip("-")
    return s or "categoria"


def list_categories(db: Session, *, parent_only: bool = False):
    q = db.query(Category)
    if parent_only:
        q = q.filter(Category.parent_id.is_(None))
    return q.order_by(Category.sort_order, Category.name).all()


def get_category(db: Session, category_id: int) -> Category:
    c = db.query(Category).filter(Category.id == category_id).first()
    if not c:
        raise NotFoundError("Categoría no encontrada")
    return c


def create_category(db: Session, *, name: str, slug: str | None = None,
                    description: str | None = None, icon: str | None = None,
                    sort_order: int = 0, parent_id: int | None = None,
                    is_active: bool = True) -> Category:
    if parent_id is not None:
        get_category(db, parent_id)
    slug = slug or slugify(name)
    if db.query(Category).filter(Category.slug == slug).first():
        raise ConflictError("Slug ya existe")
    c = Category(
        name=name, slug=slug, description=description, icon=icon,
        sort_order=sort_order, parent_id=parent_id, is_active=is_active,
    )
    db.add(c)
    db.commit()
    db.refresh(c)
    return c


def update_category(db: Session, category: Category, **fields) -> Category:
    if "slug" in fields and fields["slug"]:
        existing = db.query(Category).filter(
            Category.slug == fields["slug"], Category.id != category.id
        ).first()
        if existing:
            raise ConflictError("Slug ya existe")
    for k, v in fields.items():
        if v is not None:
            setattr(category, k, v)
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category: Category) -> None:
    has_resources = db.query(Resource).filter(
        (Resource.category_id == category.id) | (Resource.subcategory_id == category.id)
    ).first()
    if has_resources:
        raise ConflictError("La categoría tiene recursos asociados")
    has_children = db.query(Category).filter(Category.parent_id == category.id).first()
    if has_children:
        raise ConflictError("La categoría tiene subcategorías")
    db.delete(category)
    db.commit()
