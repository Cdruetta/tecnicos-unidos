"""Crea categorías iniciales de forma idempotente."""
from app.core.database import SessionLocal
from app.models.category import Category
from app.services.category_service import slugify

INITIAL = [
    "Sistemas operativos", "Windows", "Linux", "Drivers", "BIOS y firmware",
    "Reparación de PC", "Diagnóstico", "Recuperación de datos",
    "Seguridad informática", "Redes", "Software", "Herramientas técnicas",
    "Electrónica", "Manuales", "Tutoriales", "Videos",
    "Scripts y automatizaciones",
]


def main() -> None:
    db = SessionLocal()
    try:
        for name in INITIAL:
            slug = slugify(name)
            if not db.query(Category).filter(Category.slug == slug).first():
                db.add(Category(name=name, slug=slug, parent_id=None))
                print(f"Categoría creada: {name}")
            else:
                print(f"Categoría ya existe: {name}")
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    main()
