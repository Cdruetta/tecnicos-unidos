"""Gestión de rutas de almacenamiento físico en el host."""
from datetime import datetime
from pathlib import Path

from app.core.config import settings

STORAGE_ROOT = Path(settings.STORAGE_ROOT).resolve()
UPLOADS_DIR = STORAGE_ROOT / "uploads"
QUARANTINE_DIR = STORAGE_ROOT / "quarantine"
QUARANTINE_PENDING_DIR = QUARANTINE_DIR / "pending"
QUARANTINE_REJECTED_DIR = QUARANTINE_DIR / "rejected"
THUMBNAILS_DIR = STORAGE_ROOT / "thumbnails"
BACKUPS_DIR = STORAGE_ROOT / "backups"


def ensure_dirs() -> None:
    for d in (
        UPLOADS_DIR, QUARANTINE_PENDING_DIR, QUARANTINE_REJECTED_DIR,
        THUMBNAILS_DIR, BACKUPS_DIR / "db", BACKUPS_DIR / "files",
    ):
        d.mkdir(parents=True, exist_ok=True)


def safe_join(base: Path, *parts: str) -> Path:
    target = base.joinpath(*parts).resolve()
    if not str(target).startswith(str(base.resolve())):
        raise ValueError("path_traversal")
    return target


def upload_path_for(stored_filename: str) -> Path:
    today = datetime.utcnow()
    subdir = UPLOADS_DIR / f"{today.year:04d}" / f"{today.month:02d}"
    subdir.mkdir(parents=True, exist_ok=True)
    return subdir / stored_filename
