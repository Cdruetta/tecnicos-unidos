"""Endpoints de recursos."""
from fastapi import APIRouter, File, Form, Request, UploadFile, status
from fastapi.responses import FileResponse

from app.api.deps import CurrentUser, DbSession
from app.core.rate_limit import limiter
from app.core.config import settings
from app.schemas.common import MessageResponse
from app.schemas.resource import ResourceOut, ResourceUpdate
from app.services import download_service, resource_service

router = APIRouter(prefix="/resources", tags=["resources"])


def _serialize(r):
    return ResourceOut(
        id=r.id, title=r.title, description=r.description,
        resource_type=r.resource_type, version=r.version,
        category_id=r.category_id, subcategory_id=r.subcategory_id,
        user_id=r.user_id, original_filename=r.original_filename,
        extension=r.extension, mime_type=r.mime_type, size_bytes=r.size_bytes,
        status=r.status, download_count=r.download_count,
        created_at=r.created_at, published_at=r.published_at,
        tags=[t.name for t in r.tags] if getattr(r, "tags", None) else [],
    )


@router.get("")
def list_resources(
    db: DbSession, page: int = 1, page_size: int = 20,
    search: str | None = None, category_id: int | None = None,
    subcategory_id: int | None = None, tag: str | None = None,
    user_id: int | None = None, resource_type: str | None = None,
    status_filter: str | None = "PUBLICADO", sort: str = "-created_at",
):
    items, total = resource_service.list_resources(
        db, page=page, page_size=page_size, search=search,
        category_id=category_id, subcategory_id=subcategory_id,
        tag=tag, user_id=user_id, resource_type=resource_type,
        status=status_filter, sort=sort,
    )
    return {
        "items": [_serialize(r) for r in items],
        "total": total, "page": page, "page_size": page_size,
        "pages": (total + page_size - 1) // page_size,
    }


@router.post("", response_model=ResourceOut, status_code=status.HTTP_201_CREATED)
@limiter.limit(settings.RATE_LIMIT_UPLOAD)
async def create_resource(
    request: Request, user: CurrentUser, db: DbSession,
    file: UploadFile = File(...),
    title: str = Form(...),
    description: str = Form(...),
    resource_type: str = Form(...),
    category_id: int = Form(...),
    subcategory_id: int | None = Form(None),
    version: str | None = Form(None),
    tag_names: str = Form(""),
):
    tags = [t.strip() for t in tag_names.split(",") if t.strip()]
    res = await resource_service.create_resource(
        db, user=user, title=title, description=description,
        resource_type=resource_type, category_id=category_id,
        subcategory_id=subcategory_id, version=version,
        tag_names=tags, file=file,
    )
    return _serialize(res)


@router.get("/{resource_id}", response_model=ResourceOut)
def get_resource(resource_id: int, db: DbSession):
    return _serialize(resource_service.get_resource(db, resource_id))


@router.patch("/{resource_id}", response_model=ResourceOut)
def update_resource(resource_id: int, payload: ResourceUpdate, user: CurrentUser, db: DbSession):
    r = resource_service.get_resource(db, resource_id)
    r = resource_service.update_resource(db, r, user, **payload.model_dump(exclude_unset=True))
    return _serialize(r)


@router.delete("/{resource_id}", response_model=MessageResponse)
def delete_resource(resource_id: int, user: CurrentUser, db: DbSession):
    r = resource_service.get_resource(db, resource_id)
    resource_service.delete_resource(db, r, user)
    return MessageResponse(message="Recurso eliminado")


@router.get("/{resource_id}/download")
def download_resource(resource_id: int, request: Request, user: CurrentUser, db: DbSession):
    r = resource_service.get_resource(db, resource_id)
    path = resource_service.get_download_path(r)
    download_service.record_download(
        db, resource=r, user_id=user.id,
        ip=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent"),
    )
    return FileResponse(
        path=str(path), filename=r.original_filename,
        media_type=r.mime_type or "application/octet-stream",
    )
