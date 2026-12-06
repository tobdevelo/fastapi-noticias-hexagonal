from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from app.adapters.persistence.mysql.config.database import get_db
from app.adapters.persistence.mysql.user_mysql_adapter import UserMySQLAdapter
from app.common.security import decode_access_token

security_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    db: Session = Depends(get_db),
) -> dict:
    token = credentials.credentials
    try:
        payload = decode_access_token(token)
    except Exception:
        payload = None

    if not payload or "sub" not in payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = int(payload["sub"])
    repo = UserMySQLAdapter(db)
    user = repo.find_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario no encontrado.",
        )

    rol_val = user.rol.value if hasattr(user.rol, "value") else str(user.rol)
    return {
        "sub": str(user.id),
        "id": user.id,
        "user_id": user.id,
        "email": user.email,
        "rol": rol_val,
    }