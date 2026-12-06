from dataclasses import dataclass
from typing import Optional
from app.domain.constants import NoticiaEstado


@dataclass
class CreateNoticiaCommand:
    titulo: str
    contenido: str
    usuario_id: int
    estado: NoticiaEstado = NoticiaEstado.PUBLICADA


@dataclass
class UpdateNoticiaCommand:
    noticia_id: int
    titulo: Optional[str] = None
    contenido: Optional[str] = None
    estado: Optional[NoticiaEstado] = None