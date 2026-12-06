from dataclasses import dataclass
from typing import Optional
from app.domain.constants import UserRole


@dataclass
class RegisterUserCommand:
    nombre: str
    email: str
    password: str
    rol: UserRole = UserRole.USER


@dataclass
class LoginUserCommand:
    email: str
    password: str


@dataclass
class UpdateUserCommand:
    user_id: int
    nombre: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    rol: Optional[UserRole] = None