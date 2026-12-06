from abc import ABC, abstractmethod
from typing import List
from app.application.dto.command.user_commands import (
    LoginUserCommand,
    RegisterUserCommand,
    UpdateUserCommand,
)
from app.application.dto.queries.user_queries import GetUserByIdQuery
from app.domain.models.user import User


class UserUseCase(ABC):
    @abstractmethod
    def register(self, command: RegisterUserCommand) -> User: ...

    @abstractmethod
    def login(self, command: LoginUserCommand) -> dict: ...

    @abstractmethod
    def get_by_id(self, query: GetUserByIdQuery, current_user: dict) -> User: ...

    @abstractmethod
    def list_all(self, current_user: dict) -> List[User]: ...

    @abstractmethod
    def update(self, command: UpdateUserCommand, current_user: dict) -> User: ...

    @abstractmethod
    def delete(self, user_id: int, current_user: dict) -> None: ...