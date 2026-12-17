"""Lógica de usuarios."""
from sqlalchemy.orm import Session, joinedload

from app.core.exceptions import ConflictError, NotFoundError
from app.core.security import hash_password
from app.models.role import Role
from app.models.user import User


def list_users(db: Session, *, page: int = 1, page_size: int = 20, search: str | None = None):
    q = db.query(User).options(joinedload(User.role))
    if search:
        like = f"%{search}%"
        q = q.filter((User.username.ilike(like)) | (User.email.ilike(like)))
    total = q.count()
    items = q.order_by(User.id).offset((page - 1) * page_size).limit(page_size).all()
    return items, total


def get_user(db: Session, user_id: int) -> User:
    user = db.query(User).options(joinedload(User.role)).filter(User.id == user_id).first()
    if not user:
        raise NotFoundError("Usuario no encontrado")
    return user


def create_user_admin(db: Session, *, username: str, email: str, password: str,
                      role_name: str = "USER", first_name: str | None = None,
                      last_name: str | None = None) -> User:
    if db.query(User).filter(User.email == email.lower()).first():
        raise ConflictError("Email ya registrado")
    if db.query(User).filter(User.username == username).first():
        raise ConflictError("Usuario ya existe")
    role = db.query(Role).filter(Role.name == role_name).first()
    if not role:
        raise NotFoundError(f"Rol {role_name} no existe")
    user = User(
        role_id=role.id,
        username=username,
        email=email.lower(),
        password_hash=hash_password(password),
        first_name=first_name,
        last_name=last_name,
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user_admin(db: Session, user: User, **fields) -> User:
    if "email" in fields and fields["email"]:
        fields["email"] = fields["email"].lower()
        existing = db.query(User).filter(User.email == fields["email"], User.id != user.id).first()
        if existing:
            raise ConflictError("Email ya registrado")
    if "role" in fields and fields["role"]:
        role = db.query(Role).filter(Role.name == fields["role"]).first()
        if not role:
            raise NotFoundError(f"Rol {fields['role']} no existe")
        user.role_id = role.id
        fields.pop("role")
    for k, v in fields.items():
        if v is not None:
            setattr(user, k, v)
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user: User) -> None:
    db.delete(user)
    db.commit()


def set_active(db: Session, user: User, active: bool) -> User:
    user.is_active = active
    db.commit()
    db.refresh(user)
    return user


def reset_user_password(db: Session, user: User, new_password: str) -> None:
    user.password_hash = hash_password(new_password)
    db.commit()
