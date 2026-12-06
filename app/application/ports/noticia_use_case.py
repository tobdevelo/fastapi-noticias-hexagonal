from abc import ABC, abstractmethod
from typing import List
from app.application.dto.command.noticia_commands import (
    CreateNoticiaCommand,
    UpdateNoticiaCommand,
)
from app.application.dto.queries.noticia_queries import GetNoticiaByIdQuery
from app.domain.models.noticia import Noticia


class NoticiaUseCase(ABC):
    @abstractmethod
    def create(self, command: CreateNoticiaCommand) -> Noticia: ...

    @abstractmethod
    def get_by_id(self, query: GetNoticiaByIdQuery) -> Noticia: ...

    @abstractmethod
    def list_all(self) -> List[Noticia]: ...

    @abstractmethod
    def update(self, command: UpdateNoticiaCommand, current_user: dict) -> Noticia: ...

    @abstractmethod
    def delete(self, noticia_id: int, current_user: dict) -> None: ...