from typing import List
from app.application.dto.command.user_commands import (
    LoginUserCommand,
    RegisterUserCommand,
    UpdateUserCommand,
)
from app.application.dto.queries.user_queries import GetUserByIdQuery
from app.application.ports.user_use_case import UserUseCase
from app.common.security import create_access_token, hash_password, verify_password
from app.domain.constants import UserRole
from app.domain.exceptions import (
    ConflictException,
    ForbiddenException,
    NotFoundException,
    UnauthorizedException,
)
from app.domain.models.user import User
from app.domain.ports.user_repository_port import UserRepositoryPort
from app.domain.value_objects import EmailAddress


class UserService(UserUseCase):
    def __init__(self, user_repository: UserRepositoryPort):
        self.user_repository = user_repository

    def register(self, command: RegisterUserCommand) -> User:
        EmailAddress(command.email)
        if self.user_repository.find_by_email(command.email):
            raise ConflictException("El correo ya está registrado")

        user = User(
            id=None,
            nombre=command.nombre,
            email=command.email,
            password_hash=hash_password(command.password),
            rol=command.rol,
        )
        return self.user_repository.save(user)

    def login(self, command: LoginUserCommand) -> dict:
        user = self.user_repository.find_by_email(command.email)
        if not user or not verify_password(command.password, user.password_hash):
            raise UnauthorizedException("Correo o contraseña incorrectos")

        rol_str = user.rol.value if hasattr(user.rol, "value") else user.rol
        token = create_access_token({"sub": str(user.id), "email": user.email, "rol": rol_str})
        return {"access_token": token, "token_type": "bearer", "rol": rol_str}

    def get_by_id(self, query: GetUserByIdQuery, current_user: dict) -> User:
        if current_user["rol"] != UserRole.ADMIN.value and int(current_user["sub"]) != query.user_id:
            raise ForbiddenException("Solo un administrador o el propio usuario puede consultar este perfil")

        user = self.user_repository.find_by_id(query.user_id)
        if not user:
            raise NotFoundException(f"Usuario con id {query.user_id} no encontrado")
        return user

    def list_all(self, current_user: dict) -> List[User]:
        if current_user["rol"] != UserRole.ADMIN.value:
            raise ForbiddenException("Solo los administradores pueden listar todos los usuarios")
        return self.user_repository.find_all()

    def update(self, command: UpdateUserCommand, current_user: dict) -> User:
        if current_user["rol"] != UserRole.ADMIN.value and int(current_user["sub"]) != command.user_id:
            raise ForbiddenException("No tiene permisos para actualizar este usuario")

        user = self.user_repository.find_by_id(command.user_id)
        if not user:
            raise NotFoundException(f"Usuario con id {command.user_id} no encontrado")

        if command.nombre is not None:
            user.nombre = command.nombre
        if command.email is not None:
            EmailAddress(command.email)
            existing = self.user_repository.find_by_email(command.email)
            if existing and existing.id != user.id:
                raise ConflictException("El correo ya está en uso por otro usuario")
            user.email = command.email
        if command.password is not None:
            user.password_hash = hash_password(command.password)
        if command.rol is not None:
            if current_user["rol"] != UserRole.ADMIN.value:
                raise ForbiddenException("Solo un administrador puede cambiar el rol de un usuario")
            user.rol = command.rol

        return self.user_repository.update(user)

    def delete(self, user_id: int, current_user: dict) -> None:
        if current_user["rol"] != UserRole.ADMIN.value:
            raise ForbiddenException("Solo un administrador puede eliminar usuarios")

        user = self.user_repository.find_by_id(user_id)
        if not user:
            raise NotFoundException(f"Usuario con id {user_id} no encontrado")
        self.user_repository.delete(user_id)