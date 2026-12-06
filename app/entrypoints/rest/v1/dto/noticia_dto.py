from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class NoticiaCreateRequest(BaseModel):
    titulo: str = Field(..., min_length=5, max_length=200, examples=["Nueva arquitectura en produccion"])
    contenido: str = Field(..., min_length=10, examples=["Desarrollo implementado bajo arquitectura hexagonal con FastAPI y MySQL."])
    estado: str = Field(default="BORRADOR", examples=["PUBLICADA"])


class NoticiaUpdateRequest(BaseModel):
    titulo: Optional[str] = Field(None, min_length=5, max_length=200)
    contenido: Optional[str] = Field(None, min_length=10)
    estado: Optional[str] = None


class NoticiaResponse(BaseModel):
    id: int
    titulo: str
    contenido: str
    estado: str
    autor_id: int
    creado_en: Optional[datetime] = None
    actualizado_en: Optional[datetime] = None

    class Config:
        from_attributes = True