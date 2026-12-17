"""Crea administrador inicial desde variables de entorno (idempotente)."""
import os
import sys

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.role import Role
from app.models.user import User


def main() -> None:
    name = os.getenv("ADMIN_NAME", "Administrador")
    email = os.getenv("ADMIN_EMAIL")
    password = os.getenv("ADMIN_PASSWORD")
    if not email or not password:
        print("ERROR: ADMIN_EMAIL y ADMIN_PASSWORD son obligatorios", file=sys.stderr)
        sys.exit(1)
    if len(password) < 8:
        print("ERROR: ADMIN_PASSWORD debe tener al menos 8 caracteres", file=sys.stderr)
        sys.exit(1)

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

        existing = db.query(User).filter(User.email == email.lower()).first()
        if existing:
            print(f"Admin ya existe: {existing.email} (id={existing.id})")
            return

        username = email.split("@")[0][:50]
        if db.query(User).filter(User.username == username).first():
            username = f"admin_{email.split('@')[0][:8]}"

        user = User(
            role_id=admin_role.id, username=username, email=email.lower(),
            password_hash=hash_password(password), first_name=name,
            is_active=True, is_email_verified=True,
        )
        db.add(user)
        db.commit()
        print(f"Administrador creado: {user.email} (id={user.id}, username={user.username})")
    finally:
        db.close()


if __name__ == "__main__":
    main()
