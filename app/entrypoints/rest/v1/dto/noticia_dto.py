from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class NoticiaCreateRequest(BaseModel):
    titulo: str = Field(..., min_length=3, max_length=200, examples=["Avance Arquitectura Hexagonal"])
    contenido: str = Field(..., min_length=10, examples=["Implementación completa con FastAPI, JWT y MySQL en Railway."])
    estado: str = Field(default="PUBLICADA", examples=["PUBLICADA"])


class NoticiaUpdateRequest(BaseModel):
    titulo: Optional[str] = Field(None, min_length=3, max_length=200)
    contenido: Optional[str] = Field(None, min_length=10)
    estado: Optional[str] = None


class NoticiaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    contenido: str
    usuario_id: int
    estado: str
    fecha_publicacion: Optional[datetime] = None