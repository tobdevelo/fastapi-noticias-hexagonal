from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from app.domain.constants import NoticiaEstado


@dataclass
class Noticia:
    id: Optional[int]
    titulo: str
    contenido: str
    usuario_id: int
    estado: NoticiaEstado = NoticiaEstado.PUBLICADA
    fecha_publicacion: Optional[datetime] = None