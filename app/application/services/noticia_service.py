from datetime import datetime, timezone
from typing import List
from app.application.dto.command.noticia_commands import (
    CreateNoticiaCommand,
    UpdateNoticiaCommand,
)
from app.application.dto.queries.noticia_queries import GetNoticiaByIdQuery
from app.application.ports.noticia_use_case import NoticiaUseCase
from app.domain.constants import UserRole
from app.domain.exceptions import ForbiddenException, NotFoundException
from app.domain.models.noticia import Noticia
from app.domain.ports.noticia_repository_port import NoticiaRepositoryPort
from app.domain.ports.user_repository_port import UserRepositoryPort
from app.domain.value_objects import TituloNoticia


class NoticiaService(NoticiaUseCase):
    def __init__(
        self,
        noticia_repository: NoticiaRepositoryPort,
        user_repository: UserRepositoryPort,
    ):
        self.noticia_repository = noticia_repository
        self.user_repository = user_repository

    def create(self, command: CreateNoticiaCommand) -> Noticia:
        TituloNoticia(command.titulo)
        if not self.user_repository.find_by_id(command.usuario_id):
            raise NotFoundException(f"El usuario autor con id {command.usuario_id} no existe")

        noticia = Noticia(
            id=None,
            titulo=command.titulo.strip(),
            contenido=command.contenido,
            usuario_id=command.usuario_id,
            estado=command.estado,
            fecha_publicacion=datetime.now(timezone.utc),
        )
        return self.noticia_repository.save(noticia)

    def get_by_id(self, query: GetNoticiaByIdQuery) -> Noticia:
        noticia = self.noticia_repository.find_by_id(query.noticia_id)
        if not noticia:
            raise NotFoundException(f"Noticia con id {query.noticia_id} no encontrada")
        return noticia

    def list_all(self) -> List[Noticia]:
        return self.noticia_repository.find_all()

    def update(self, command: UpdateNoticiaCommand, current_user: dict) -> Noticia:
        noticia = self.noticia_repository.find_by_id(command.noticia_id)
        if not noticia:
            raise NotFoundException(f"Noticia con id {command.noticia_id} no encontrada")

        is_admin = current_user["rol"] == UserRole.ADMIN.value
        is_owner = int(current_user["sub"]) == noticia.usuario_id
        if not is_admin and not is_owner:
            raise ForbiddenException("Solo el autor de la noticia o un administrador puede modificarla")

        if command.titulo is not None:
            TituloNoticia(command.titulo)
            noticia.titulo = command.titulo.strip()
        if command.contenido is not None:
            noticia.contenido = command.contenido
        if command.estado is not None:
            noticia.estado = command.estado

        return self.noticia_repository.update(noticia)

    def delete(self, noticia_id: int, current_user: dict) -> None:
        noticia = self.noticia_repository.find_by_id(noticia_id)
        if not noticia:
            raise NotFoundException(f"Noticia con id {noticia_id} no encontrada")

        is_admin = current_user["rol"] == UserRole.ADMIN.value
        is_owner = int(current_user["sub"]) == noticia.usuario_id
        if not is_admin and not is_owner:
            raise ForbiddenException("Solo el autor de la noticia o un administrador puede eliminarla")

        self.noticia_repository.delete(noticia_id)