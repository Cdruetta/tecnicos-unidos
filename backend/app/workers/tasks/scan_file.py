"""Tarea de escaneo antivirus y publicación."""
import shutil
from datetime import datetime, timezone

from app.core.clamav import scan_file
from app.core.database import SessionLocal
from app.core.storage import (
    QUARANTINE_PENDING_DIR, QUARANTINE_REJECTED_DIR, upload_path_for,
)
from app.models.resource import Resource


def scan_resource_file(resource_id: int) -> None:
    db = SessionLocal()
    try:
        res = db.query(Resource).filter(Resource.id == resource_id).first()
        if not res:
            return
        res.status = "EN_ANALISIS"
        db.commit()

        pending_path = QUARANTINE_PENDING_DIR / res.stored_filename
        if not pending_path.exists():
            res.status = "ERROR"
            res.scan_result = "archivo no encontrado en cuarentena"
            db.commit()
            return

        status, signature = scan_file(str(pending_path))

        if status == "FOUND":
            QUARANTINE_REJECTED_DIR.mkdir(parents=True, exist_ok=True)
            target = QUARANTINE_REJECTED_DIR / res.stored_filename
            shutil.move(str(pending_path), str(target))
            res.status = "RECHAZADO"
            res.scan_result = f"FOUND: {signature}"
            db.commit()
            return

        if status == "ERROR":
            res.status = "ERROR"
            res.scan_result = f"ERROR: {signature}"
            db.commit()
            return

        target = upload_path_for(res.stored_filename)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(pending_path), str(target))
        res.status = "PUBLICADO"
        res.scan_result = "OK"
        res.published_at = datetime.now(timezone.utc)
        db.commit()
    except Exception as exc:
        try:
            res.status = "ERROR"
            res.scan_result = f"worker_exception: {exc}"
            db.commit()
        except Exception:
            pass
        raise
    finally:
        db.close()
