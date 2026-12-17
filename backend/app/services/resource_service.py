"""Lógica de recursos: subida, listado, actualización, descarga."""
import hashlib
import mimetypes
import uuid
from datetime import datetime, timezone
from pathlib import Path

import magic
from fastapi import UploadFile
from sqlalchemy.orm import Session, joinedload

from app.core.config import settings
from app.core.exceptions import ConflictError, ForbiddenError, NotFoundError
from app.core.storage import (
    QUARANTINE_PENDING_DIR, safe_join, upload_path_for, UPLOADS_DIR,
)
from app.models.category import Category
from app.models.resource import Resource
from app.models.tag import Tag
from app.models.user import User
from app.services import tag_service


def _user_storage_limit_reached(user: User, size: int) -> bool:
    return (user.storage_used_bytes + size) > settings.max_user_storage_bytes


def _validate_extension(filename: str) -> str:
    ext = Path(filename).suffix.lower().lstrip(".")
    if ext not in settings.ALLOWED_EXTENSIONS:
        raise ConflictError(f"Extensión .{ext} no permitida")
    return ext


async def create_resource(
    db: Session,
    *,
    user: User,
    title: str,
    description: str,
    resource_type: str,
    category_id: int,
    subcategory_id: int | None,
    version: str | None,
    tag_names: list[str],
    file: UploadFile,
) -> Resource:
    if not file.filename:
        raise ConflictError("Archivo sin nombre")
    ext = _validate_extension(file.filename)

    # Validar categoría
    cat = db.query(Category).filter(Category.id == category_id).first()
    if not cat:
        raise NotFoundError("Categoría no encontrada")
    if subcategory_id:
        sub = db.query(Category).filter(Category.id == subcategory_id).first()
        if not sub:
            raise NotFoundError("Subcategoría no encontrada")

    # Stream a cuarentena, medir tamaño y hash
    stored_name = f"{uuid.uuid4().hex}.{ext}"
    pending_path = QUARANTINE_PENDING_DIR / stored_name
    size = 0
    sha = hashlib.sha256()
    chunk_size = 1024 * 1024
    with pending_path.open("wb") as out:
        while True:
            chunk = await file.read(chunk_size)
            if not chunk:
                break
            size += len(chunk)
            if size > settings.max_file_size_bytes:
                out.close()
                pending_path.unlink(missing_ok=True)
                raise ConflictError(f"Archivo supera {settings.MAX_FILE_SIZE_MB} MB")
            sha.update(chunk)
            out.write(chunk)

    if _user_storage_limit_reached(user, size):
        pending_path.unlink(missing_ok=True)
        raise ConflictError("Cuota de almacenamiento excedida")

    # MIME real
    mime = magic.from_file(str(pending_path), mime=True) or mimetypes.guess_type(file.filename)[0] or "application/octet-stream"

    res = Resource(
        user_id=user.id,
        category_id=category_id,
        subcategory_id=subcategory_id,
        title=title,
        description=description,
        resource_type=resource_type,
        version=version,
        original_filename=file.filename,
        stored_filename=stored_name,
        extension=ext,
        mime_type=mime,
        size_bytes=size,
        checksum_sha256=sha.hexdigest(),
        status="PENDIENTE",
    )
    db.add(res)
    db.flush()

    for name in (tag_names or []):
        tag = tag_service.get_or_create_tag(db, name.strip())
        res.tags.append(tag)

    user.storage_used_bytes += size
    db.commit()
    db.refresh(res)

    # Encolar tarea de análisis
    from app.workers.tasks.scan_file import scan_resource_file
    from app.core.redis_client import get_queue
    get_queue().enqueue(scan_resource_file, res.id, job_timeout=3600)

    return res


def list_resources(
    db: Session,
    *,
    page: int = 1,
    page_size: int = 20,
    search: str | None = None,
    category_id: int | None = None,
    subcategory_id: int | None = None,
    tag: str | None = None,
    user_id: int | None = None,
    resource_type: str | None = None,
    status: str | None = "PUBLICADO",
    sort: str = "-created_at",
):
    q = db.query(Resource).options(
        joinedload(Resource.tags),
        joinedload(Resource.user),
        joinedload(Resource.category),
    )
    if status:
        q = q.filter(Resource.status == status)
    if search:
        like = f"%{search}%"
        q = q.filter((Resource.title.ilike(like)) | (Resource.description.ilike(like)))
    if category_id:
        q = q.filter(Resource.category_id == category_id)
    if subcategory_id:
        q = q.filter(Resource.subcategory_id == subcategory_id)
    if user_id:
        q = q.filter(Resource.user_id == user_id)
    if resource_type:
        q = q.filter(Resource.resource_type == resource_type)
    if tag:
        q = q.join(Resource.tags).filter(Tag.name == tag)

    allowed_sorts = {
        "created_at": Resource.created_at,
        "-created_at": Resource.created_at.desc(),
        "download_count": Resource.download_count,
        "-download_count": Resource.download_count.desc(),
        "title": Resource.title,
        "-title": Resource.title.desc(),
    }
    order = allowed_sorts.get(sort, Resource.created_at.desc())
    total = q.count()
    items = q.order_by(order).offset((page - 1) * page_size).limit(page_size).all()
    return items, total


def get_resource(db: Session, resource_id: int) -> Resource:
    r = (
        db.query(Resource)
        .options(
            joinedload(Resource.tags),
            joinedload(Resource.user),
            joinedload(Resource.category),
        )
        .filter(Resource.id == resource_id)
        .first()
    )
    if not r:
        raise NotFoundError("Recurso no encontrado")
    return r


def update_resource(db: Session, resource: Resource, user: User, **fields) -> Resource:
    if resource.user_id != user.id and user.role.name != "ADMIN":
        raise ForbiddenError("No podés editar este recurso")
    tag_names = fields.pop("tag_names", None)
    for k, v in fields.items():
        if v is not None:
            setattr(resource, k, v)
    if tag_names is not None:
        resource.tags.clear()
        for name in tag_names:
            tag = tag_service.get_or_create_tag(db, name.strip())
            resource.tags.append(tag)
    db.commit()
    db.refresh(resource)
    return resource


def delete_resource(db: Session, resource: Resource, user: User) -> None:
    if resource.user_id != user.id and user.role.name != "ADMIN":
        raise ForbiddenError("No podés eliminar este recurso")
    # Borrar archivo físico
    target = upload_path_for(resource.stored_filename)
    try:
        target.unlink(missing_ok=True)
    except OSError:
        pass
    # Reintegrar cuota
    owner = db.query(User).filter(User.id == resource.user_id).first()
    if owner:
        owner.storage_used_bytes = max(0, owner.storage_used_bytes - resource.size_bytes)
    db.delete(resource)
    db.commit()


def get_download_path(resource: Resource) -> Path:
    if resource.status != "PUBLICADO":
        raise NotFoundError("Recurso no disponible para descarga")
    path = upload_path_for(resource.stored_filename)
    if not path.exists():
        raise NotFoundError("Archivo no encontrado en almacenamiento")
    return safe_join(UPLOADS_DIR, path.relative_to(UPLOADS_DIR).as_posix())
