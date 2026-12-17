from datetime import datetime
from pydantic import BaseModel, Field


class ResourceOut(BaseModel):
    id: int
    title: str
    description: str
    resource_type: str
    version: str | None = None
    category_id: int
    subcategory_id: int | None = None
    category_name: str | None = None
    user_id: int
    author_username: str | None = None
    original_filename: str
    extension: str
    mime_type: str
    size_bytes: int
    checksum_sha256: str | None = None
    status: str
    scan_result: str | None = None
    download_count: int
    created_at: datetime
    published_at: datetime | None = None
    tags: list[str] = []

    class Config:
        from_attributes = True


class ResourceUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    resource_type: str | None = None
    version: str | None = None
    category_id: int | None = None
    subcategory_id: int | None = None
    tag_names: list[str] | None = None


class DownloadOut(BaseModel):
    id: int
    resource_id: int
    resource_title: str | None = None
    user_id: int | None = None
    downloaded_at: datetime
    result: str

    class Config:
        from_attributes = True
