from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.config.database import get_db
from app.adapters.persistence.mysql.noticia_mysql_adapter import NoticiaMySQLAdapter
from app.adapters.persistence.mysql.user_mysql_adapter import UserMySQLAdapter
from app.application.dto.command.noticia_commands import CreateNoticiaCommand, UpdateNoticiaCommand
from app.application.dto.queries.noticia_queries import GetNoticiaByIdQuery
from app.application.services.noticia_service import NoticiaService
from app.domain.constants import NoticiaEstado
from app.entrypoints.rest.v1.auth_dependency import get_current_user
from app.entrypoints.rest.v1.dto.noticia_dto import (
    NoticiaCreateRequest,
    NoticiaResponse,
    NoticiaUpdateRequest,
)

router = APIRouter(prefix="/api/v1/noticias", tags=["Noticias"])


def get_noticia_service(db: Session = Depends(get_db)) -> NoticiaService:
    return NoticiaService(NoticiaMySQLAdapter(db), UserMySQLAdapter(db))


@router.post("/", response_model=NoticiaResponse, status_code=status.HTTP_201_CREATED)
def crear_noticia(
    request: NoticiaCreateRequest,
    current_user: dict = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    cmd = CreateNoticiaCommand(
        titulo=request.titulo,
        contenido=request.contenido,
        usuario_id=current_user["id"],
        estado=NoticiaEstado(request.estado.upper()) if request.estado else NoticiaEstado.PUBLICADA,
    )
    return service.create(cmd)


@router.get("/", response_model=List[NoticiaResponse])
def listar_noticias(
    current_user: dict = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    return service.list_all()


@router.get("/{noticia_id}", response_model=NoticiaResponse)
def obtener_noticia(
    noticia_id: int,
    current_user: dict = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    return service.get_by_id(GetNoticiaByIdQuery(noticia_id=noticia_id))


@router.put("/{noticia_id}", response_model=NoticiaResponse)
def actualizar_noticia(
    noticia_id: int,
    request: NoticiaUpdateRequest,
    current_user: dict = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    cmd = UpdateNoticiaCommand(
        noticia_id=noticia_id,
        titulo=request.titulo,
        contenido=request.contenido,
        estado=NoticiaEstado(request.estado.upper()) if request.estado else None,
    )
    return service.update(cmd, current_user)


@router.delete("/{noticia_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_noticia(
    noticia_id: int,
    current_user: dict = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    service.delete(noticia_id, current_user)