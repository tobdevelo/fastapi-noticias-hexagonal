from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.noticia import Noticia


class NoticiaRepositoryPort(ABC):
    @abstractmethod
    def save(self, noticia: Noticia) -> Noticia: ...

    @abstractmethod
    def find_by_id(self, noticia_id: int) -> Optional[Noticia]: ...

    @abstractmethod
    def find_all(self) -> List[Noticia]: ...

    @abstractmethod
    def update(self, noticia: Noticia) -> Noticia: ...

    @abstractmethod
    def delete(self, noticia_id: int) -> None: ...