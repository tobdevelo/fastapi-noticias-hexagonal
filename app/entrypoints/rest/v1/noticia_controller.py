from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.config.database import get_db
from app.adapters.persistence.mysql.repositories.noticia_repository_mysql import NoticiaRepositoryMySQL
from app.application.dto.noticia_command import CreateNoticiaCommand, UpdateNoticiaCommand
from app.application.services.noticia_service import NoticiaService
from app.domain.models.user import User
from app.entrypoints.rest.v1.auth_dependency import get_current_user
from app.entrypoints.rest.v1.dto.noticia_dto import (
    NoticiaCreateRequest,
    NoticiaResponse,
    NoticiaUpdateRequest,
)

router = APIRouter(prefix="/api/v1/noticias", tags=["Noticias"])


def get_noticia_service(db: Session = Depends(get_db)) -> NoticiaService:
    return NoticiaService(NoticiaRepositoryMySQL(db))


@router.post("/", response_model=NoticiaResponse, status_code=status.HTTP_201_CREATED)
def crear_noticia(
    request: NoticiaCreateRequest,
    current_user: User = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    cmd = CreateNoticiaCommand(
        titulo=request.titulo,
        contenido=request.contenido,
        estado=request.estado,
        autor_id=current_user.id,
    )
    return service.crear_noticia(cmd)


@router.get("/", response_model=List[NoticiaResponse])
def listar_noticias(
    current_user: User = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    return service.listar_noticias()


@router.get("/{noticia_id}", response_model=NoticiaResponse)
def obtener_noticia(
    noticia_id: int,
    current_user: User = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    return service.obtener_noticia(noticia_id)


@router.put("/{noticia_id}", response_model=NoticiaResponse)
def actualizar_noticia(
    noticia_id: int,
    request: NoticiaUpdateRequest,
    current_user: User = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    cmd = UpdateNoticiaCommand(
        titulo=request.titulo,
        contenido=request.contenido,
        estado=request.estado,
    )
    return service.actualizar_noticia(noticia_id, cmd, current_user)


@router.delete("/{noticia_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_noticia(
    noticia_id: int,
    current_user: User = Depends(get_current_user),
    service: NoticiaService = Depends(get_noticia_service),
):
    service.eliminar_noticia(noticia_id, current_user)