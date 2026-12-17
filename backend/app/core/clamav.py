"""Cliente ClamAV con distinción entre OK / FOUND / ERROR."""
import clamd

from app.core.config import settings


def get_clamd() -> clamd.ClamdNetworkSocket:
    return clamd.ClamdNetworkSocket(host=settings.CLAMAV_HOST, port=settings.CLAMAV_PORT, timeout=120)


def scan_file(path: str) -> tuple[str, str]:
    try:
        result = get_clamd().scan(path)
    except Exception as exc:
        return "ERROR", f"clamd_error: {exc}"
    if not result:
        return "ERROR", "empty_response"
    status, signature = result.get(path, ("ERROR", "unknown"))
    if status == "OK":
        return "OK", "OK"
    if status == "FOUND":
        return "FOUND", signature
    return "ERROR", f"{status}: {signature}"
