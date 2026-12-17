"""Endpoints de recursos."""
from fastapi import APIRouter, File, Form, Request, UploadFile, status
from fastapi.responses import FileResponse

from app.api.deps import CurrentUser, DbSession, OptionalUser
from app.models.user import User
from app.core.rate_limit import limiter
from app.core.config import settings
from app.core.security import create_download_token, decode_download_token
from app.core.exceptions import UnauthorizedError
from app.schemas.common import MessageResponse
from app.schemas.resource import ResourceOut, ResourceUpdate
from app.services import download_service, resource_service

router = APIRouter(prefix="/resources", tags=["resources"])


def _serialize(r, viewer=None):
    can_view_scan = viewer is not None and (
        (getattr(viewer, "role", None) and viewer.role.name == "ADMIN") or viewer.id == r.user_id
    )
    return ResourceOut(
        id=r.id,
        title=r.title,
        description=r.description,
        resource_type=r.resource_type,
        version=r.version,
        category_id=r.category_id,
        subcategory_id=r.subcategory_id,
        category_name=r.category.name if getattr(r, "category", None) else None,
        user_id=r.user_id,
        author_username=r.user.username if getattr(r, "user", None) else None,
        original_filename=r.original_filename,
        extension=r.extension,
        mime_type=r.mime_type,
        size_bytes=r.size_bytes,
        checksum_sha256=r.checksum_sha256,
        status=r.status,
        scan_result=r.scan_result if can_view_scan else None,
        download_count=r.download_count,
        created_at=r.created_at,
        published_at=r.published_at,
        tags=[t.name for t in r.tags] if getattr(r, "tags", None) else [],
    )


@router.get("")
def list_resources(
    db: DbSession,
    viewer: OptionalUser,
    page: int = 1,
    page_size: int = 20,
    search: str | None = None,
    category_id: int | None = None,
    subcategory_id: int | None = None,
    tag: str | None = None,
    user_id: int | None = None,
    resource_type: str | None = None,
    status_filter: str | None = "PUBLICADO",
    sort: str = "-created_at",
):
    items, total = resource_service.list_resources(
        db, page=page, page_size=page_size, search=search,
        category_id=category_id, subcategory_id=subcategory_id,
        tag=tag, user_id=user_id, resource_type=resource_type,
        status=status_filter, sort=sort,
    )
    return {
        "items": [_serialize(r, viewer) for r in items],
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
    return _serialize(res, user)


@router.get("/{resource_id}", response_model=ResourceOut)
def get_resource(resource_id: int, db: DbSession, viewer: OptionalUser):
    return _serialize(resource_service.get_resource(db, resource_id), viewer)


@router.patch("/{resource_id}", response_model=ResourceOut)
def update_resource(resource_id: int, payload: ResourceUpdate, user: CurrentUser, db: DbSession):
    r = resource_service.get_resource(db, resource_id)
    r = resource_service.update_resource(db, r, user, **payload.model_dump(exclude_unset=True))
    return _serialize(r, user)


@router.delete("/{resource_id}", response_model=MessageResponse)
def delete_resource(resource_id: int, user: CurrentUser, db: DbSession):
    r = resource_service.get_resource(db, resource_id)
    resource_service.delete_resource(db, r, user)
    return MessageResponse(message="Recurso eliminado")


@router.post("/{resource_id}/download-token")
def create_resource_download_token(resource_id: int, user: CurrentUser, db: DbSession):
    # Ensure resource exists and is downloadable.
    r = resource_service.get_resource(db, resource_id)
    resource_service.get_download_path(r)
    token = create_download_token(user_id=user.id, resource_id=r.id)
    return {"token": token, "expires_in": 300}


@router.get("/{resource_id}/download")
def download_resource(
    resource_id: int,
    request: Request,
    db: DbSession,
    viewer: OptionalUser,
    token: str | None = None,
):
    r = resource_service.get_resource(db, resource_id)
    path = resource_service.get_download_path(r)

    user_id: int | None = viewer.id if viewer else None
    if token:
        try:
            payload = decode_download_token(token)
        except ValueError:
            raise UnauthorizedError("Token de descarga inválido o expirado")
        if int(payload.get("rid", -1)) != r.id:
            raise UnauthorizedError("Token de descarga inválido para este recurso")
        token_user = db.query(User).filter(User.id == int(payload["sub"])).first()
        if not token_user or not token_user.is_active:
            raise UnauthorizedError("Usuario inactivo o inexistente")
        user_id = token_user.id

    if user_id is None:
        raise UnauthorizedError("Token no provisto")

    download_service.record_download(
        db, resource=r, user_id=user_id,
        ip=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent"),
    )
    return FileResponse(
        path=str(path), filename=r.original_filename,
        media_type=r.mime_type or "application/octet-stream",
    )
