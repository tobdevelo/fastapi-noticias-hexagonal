from typing import List, Optional
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.models import UserModel
from app.domain.models.user import User
from app.domain.ports.user_repository_port import UserRepositoryPort


class UserMySQLAdapter(UserRepositoryPort):
    def __init__(self, db: Session):
        self.db = db

    def _to_domain(self, model: UserModel) -> User:
        return User(
            id=model.id,
            nombre=model.nombre,
            email=model.email,
            password_hash=model.password_hash,
            rol=model.rol,
            activo=model.activo,
            creado_en=model.creado_en,
        )

    def save(self, user: User) -> User:
        model = UserModel(
            nombre=user.nombre,
            email=user.email,
            password_hash=user.password_hash,
            rol=user.rol,
            activo=user.activo,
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
            model.nombre = user.nombre
            model.email = user.email
            model.password_hash = user.password_hash
            model.rol = user.rol
            model.activo = user.activo
            self.db.commit()
            self.db.refresh(model)
        return self._to_domain(model)

    def delete(self, user_id: int) -> None:
        model = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if model:
            self.db.delete(model)
            self.db.commit()