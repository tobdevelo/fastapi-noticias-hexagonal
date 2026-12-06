class DomainException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundException(DomainException):
    def __init__(self, message: str = "Recurso no encontrado"):
        super().__init__(message, status_code=404)


class UnauthorizedException(DomainException):
    def __init__(self, message: str = "Credenciales inválidas o token expirado"):
        super().__init__(message, status_code=401)


class ForbiddenException(DomainException):
    def __init__(self, message: str = "No tiene permisos para realizar esta operación"):
        super().__init__(message, status_code=403)


class ConflictException(DomainException):
    def __init__(self, message: str = "Conflicto: el recurso ya existe"):
        super().__init__(message, status_code=409)