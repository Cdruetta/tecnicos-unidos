"""Minimal SMTP email delivery."""
import logging
import smtplib
from email.message import EmailMessage

from app.core.config import settings

logger = logging.getLogger(__name__)


def send_email(*, to: str, subject: str, text: str) -> bool:
    if not settings.SMTP_ENABLED:
        logger.info("SMTP disabled; skipped email to %s (%s)", to, subject)
        return False

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = settings.SMTP_FROM
    msg["To"] = to
    msg.set_content(text)

    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=20) as smtp:
        if settings.SMTP_TLS:
            smtp.starttls()
        if settings.SMTP_USER:
            smtp.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
        smtp.send_message(msg)
    return True


def send_password_reset_email(*, to: str, token: str) -> bool:
    base = settings.FRONTEND_URL.rstrip("/")
    link = f"{base}/reset-password?token={token}"
    text = (
        "Recibimos una solicitud para restablecer tu contraseña en Técnicos Unidos.\n\n"
        f"Usá este enlace para crear una contraseña nueva:\n{link}\n\n"
        "Si no pediste este cambio, podés ignorar este mensaje.\n"
        "El enlace vence en 1 hora."
    )
    return send_email(to=to, subject="Restablecer contraseña - Técnicos Unidos", text=text)
