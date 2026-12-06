import re
from dataclasses import dataclass
from app.domain.exceptions import DomainException


@dataclass(frozen=True)
class EmailAddress:
    value: str

    def __post_init__(self):
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", self.value):
            raise DomainException(f"Formato de correo inválido: {self.value}", 400)


@dataclass(frozen=True)
class TituloNoticia:
    value: str

    def __post_init__(self):
        if not self.value or len(self.value.strip()) < 5:
            raise DomainException("El título de la noticia debe tener al menos 5 caracteres", 400)