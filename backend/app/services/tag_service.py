"""Lógica de etiquetas."""
from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.models.tag import Tag
from app.services.category_service import slugify


def list_tags(db: Session):
    return db.query(Tag).order_by(Tag.name).all()


def get_or_create_tag(db: Session, name: str) -> Tag:
    tag = db.query(Tag).filter(Tag.name == name).first()
    if tag:
        return tag
    slug = slugify(name)
    if db.query(Tag).filter(Tag.slug == slug).first():
        slug = f"{slug}-{name[:4].lower()}"
    tag = Tag(name=name, slug=slug)
    db.add(tag)
    db.flush()
    return tag


def create_tag(db: Session, name: str) -> Tag:
    if db.query(Tag).filter(Tag.name == name).first():
        raise ConflictError("Etiqueta ya existe")
    return get_or_create_tag(db, name)


def delete_tag(db: Session, tag: Tag) -> None:
    db.delete(tag)
    db.commit()


def get_tag(db: Session, tag_id: int) -> Tag:
    t = db.query(Tag).filter(Tag.id == tag_id).first()
    if not t:
        raise NotFoundError("Etiqueta no encontrada")
    return t
