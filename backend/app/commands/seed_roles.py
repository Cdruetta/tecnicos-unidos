"""Crea roles base (ADMIN, USER) de forma idempotente."""
from app.core.database import SessionLocal
from app.models.role import Role


def main() -> None:
    db = SessionLocal()
    try:
        for name, desc in (("ADMIN", "Administrador"), ("USER", "Usuario estándar")):
            if not db.query(Role).filter(Role.name == name).first():
                db.add(Role(name=name, description=desc))
                print(f"Rol creado: {name}")
            else:
                print(f"Rol ya existe: {name}")
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    main()
