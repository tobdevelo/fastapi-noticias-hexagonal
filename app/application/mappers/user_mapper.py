from app.domain.models.user import User


class UserApplicationMapper:
    @staticmethod
    def to_dict(user: User) -> dict:
        return {
            "id": user.id,
            "nombre": user.nombre,
            "email": user.email,
            "rol": user.rol.value if hasattr(user.rol, "value") else user.rol,
        }