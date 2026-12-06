from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserUpdateRequest(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=6, max_length=100)
    rol: Optional[str] = None
    activo: Optional[bool] = None


class UserResponse(BaseModel):
    id: int
    nombre: str
    email: str
    rol: str
    activo: bool
    creado_en: Optional[datetime] = None

    class Config:
        from_attributes = True