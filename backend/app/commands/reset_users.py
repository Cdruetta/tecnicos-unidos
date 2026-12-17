"""Destructively reset all users and create one ADMIN account.

Deletes users plus dependent rows (refresh tokens, downloads, resources,
audit logs). Stored files on disk are NOT removed. Requires explicit
confirmation and credentials through environment variables:

  RESET_USERS_CONFIRM=YES
  RESET_ADMIN_USERNAME=cristianD
  RESET_ADMIN_EMAIL=cristiand@example.com
  RESET_ADMIN_PASSWORD=...
  python -m app.commands.reset_users
"""
import os
import sys

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.audit_log import AuditLog
from app.models.download import Download
from app.models.refresh_token import RefreshToken
from app.models.resource import Resource
from app.models.role import Role
from app.models.user import User


def _credentials() -> tuple[str, str, str]:
    username = os.getenv("RESET_ADMIN_USERNAME")
    email = os.getenv("RESET_ADMIN_EMAIL")
    password = os.getenv("RESET_ADMIN_PASSWORD")
    missing = [
        name for name, value in (
            ("RESET_ADMIN_USERNAME", username),
            ("RESET_ADMIN_EMAIL", email),
            ("RESET_ADMIN_PASSWORD", password),
        ) if not value
    ]
    if missing:
        print(f"ERROR: missing environment variables: {', '.join(missing)}", file=sys.stderr)
        sys.exit(2)
    if len(password) < 8:
        print("ERROR: RESET_ADMIN_PASSWORD must have at least 8 characters", file=sys.stderr)
        sys.exit(2)
    return username, email.lower(), password


def main() -> None:
    if os.getenv("RESET_USERS_CONFIRM") != "YES":
        print(
            "ERROR: this deletes all users and dependent data. "
            "Set RESET_USERS_CONFIRM=YES to proceed.",
            file=sys.stderr,
        )
        sys.exit(2)

    username, email, password = _credentials()

    db = SessionLocal()
    try:
        admin_role = db.query(Role).filter(Role.name == "ADMIN").first()
        if not admin_role:
            admin_role = Role(name="ADMIN", description="Administrador")
            db.add(admin_role)
            db.flush()
        if not db.query(Role).filter(Role.name == "USER").first():
            db.add(Role(name="USER", description="Usuario estándar"))
            db.flush()

        db.query(RefreshToken).delete(synchronize_session=False)
        db.query(Download).delete(synchronize_session=False)
        db.query(Resource).delete(synchronize_session=False)
        db.query(AuditLog).delete(synchronize_session=False)
        db.query(User).delete(synchronize_session=False)

        user = User(
            role_id=admin_role.id,
            username=username,
            email=email,
            password_hash=hash_password(password),
            is_active=True,
            is_email_verified=True,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        print(
            f"Admin created: {user.username} <{user.email}> "
            f"(id={user.id}, role=ADMIN)"
        )
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
