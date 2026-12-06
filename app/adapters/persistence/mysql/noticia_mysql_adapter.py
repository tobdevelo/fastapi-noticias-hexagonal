from typing import List, Optional
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.models import UserModel
from app.domain.constants import UserRole
from app.domain.models.user import User
from app.domain.ports.user_repository_port import UserRepositoryPort


class UserMySQLAdapter(UserRepositoryPort):
    def __init__(self, db: Session):
        self.db = db

    def _to_domain(self, model: UserModel) -> User:
        rol_enum = UserRole(model.rol) if model.rol in [r.value for r in UserRole] else UserRole.USER
        return User(
            id=model.id,
            nombre=model.nombre,
            email=model.email,
            password_hash=model.password_hash,
            rol=rol_enum,
        )

    def save(self, user: User) -> User:
        rol_val = user.rol.value if hasattr(user.rol, "value") else str(user.rol)
        model = UserModel(
            nombre=user.nombre,
            email=user.email,
            password_hash=user.password_hash,
            rol=rol_val,
            activo=True,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self._to_domain(model)

    def find_by_id(self, user_id: int) -> Optional[User]:
        model = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        return self._to_domain(model) if model else None

    def find_by_email(self, email: str) -> Optional[User]:
        model = self.db.query(UserModel).filter(UserModel.email == email).first()
        return self._to_domain(model) if model else None

    def find_all(self) -> List[User]:
        models = self.db.query(UserModel).all()
        return [self._to_domain(m) for m in models]

    def update(self, user: User) -> User:
        model = self.db.query(UserModel).filter(UserModel.id == user.id).first()
        if model:
            rol_val = user.rol.value if hasattr(user.rol, "value") else str(user.rol)
            model.nombre = user.nombre
            model.email = user.email
            model.password_hash = user.password_hash
            model.rol = rol_val
            self.db.commit()
            self.db.refresh(model)
        return self._to_domain(model)

    def delete(self, user_id: int) -> None:
        model = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if model:
            self.db.delete(model)
            self.db.commit()