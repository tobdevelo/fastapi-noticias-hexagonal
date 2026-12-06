from dataclasses import dataclass
from typing import Optional
from app.domain.constants import UserRole


@dataclass
class User:
    id: Optional[int]
    nombre: str
    email: str
    password_hash: str
    rol: UserRole = UserRole.USER