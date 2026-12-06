from enum import Enum


class UserRole(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"


class NoticiaEstado(str, Enum):
    BORRADOR = "BORRADOR"
    PUBLICADA = "PUBLICADA"