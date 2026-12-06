from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.config.database import get_db
from app.adapters.persistence.mysql.user_mysql_adapter import UserMySQLAdapter
from app.application.dto.command.user_commands import LoginUserCommand, RegisterUserCommand
from app.application.services.user_service import UserService
from app.domain.constants import UserRole
from app.entrypoints.rest.v1.dto.auth_dto import LoginRequest, RegisterRequest, TokenResponse
from app.entrypoints.rest.v1.dto.user_dto import UserResponse

router = APIRouter(prefix="/api/v1/auth", tags=["Autenticación"])


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(UserMySQLAdapter(db))


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def registrar_usuario(
    request: RegisterRequest,
    service: UserService = Depends(get_user_service),
):
    cmd = RegisterUserCommand(
        nombre=request.nombre,
        email=request.email,
        password=request.password,
        rol=UserRole(request.rol.upper()),
    )
    return service.register(cmd)


@router.post("/login", response_model=TokenResponse)
def iniciar_sesion(
    request: LoginRequest,
    service: UserService = Depends(get_user_service),
):
    cmd = LoginUserCommand(email=request.email, password=request.password)
    result = service.login(cmd)
    if isinstance(result, dict):
        return TokenResponse(
            access_token=result.get("access_token", ""),
            token_type=result.get("token_type", "bearer"),
        )
    return TokenResponse(access_token=str(result))