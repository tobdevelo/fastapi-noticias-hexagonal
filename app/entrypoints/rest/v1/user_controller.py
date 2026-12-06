from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.config.database import get_db
from app.adapters.persistence.mysql.repositories.user_repository_mysql import UserRepositoryMySQL
from app.application.dto.user_command import UpdateUserCommand
from app.application.services.user_service import UserService
from app.domain.models.user import User
from app.entrypoints.rest.v1.auth_dependency import get_current_user
from app.entrypoints.rest.v1.dto.user_dto import UserResponse, UserUpdateRequest

router = APIRouter(prefix="/api/v1/users", tags=["Usuarios"])


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(UserRepositoryMySQL(db))


@router.get("/", response_model=List[UserResponse])
def listar_usuarios(
    current_user: User = Depends(get_current_user),
    service: UserService = Depends(get_user_service),
):
    return service.listar_usuarios(current_user)


@router.get("/{user_id}", response_model=UserResponse)
def obtener_usuario(
    user_id: int,
    current_user: User = Depends(get_current_user),
    service: UserService = Depends(get_user_service),
):
    return service.obtener_usuario(user_id, current_user)


@router.put("/{user_id}", response_model=UserResponse)
def actualizar_usuario(
    user_id: int,
    request: UserUpdateRequest,
    current_user: User = Depends(get_current_user),
    service: UserService = Depends(get_user_service),
):
    cmd = UpdateUserCommand(
        nombre=request.nombre,
        email=request.email,
        password=request.password,
        rol=request.rol,
        activo=request.activo,
    )
    return service.actualizar_usuario(user_id, cmd, current_user)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_usuario(
    user_id: int,
    current_user: User = Depends(get_current_user),
    service: UserService = Depends(get_user_service),
):
    service.eliminar_usuario(user_id, current_user)