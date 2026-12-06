from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100, examples=["Jorge Tajan"])
    email: EmailStr = Field(..., examples=["usuario@unab.edu.co"])
    password: str = Field(..., min_length=6, max_length=100, examples=["ClaveSegura2026*"])
    rol: str = Field(default="USER", examples=["USER"])


class LoginRequest(BaseModel):
    email: EmailStr = Field(..., examples=["user.prueba@unab.edu.co"])
    password: str = Field(..., examples=["UserPrueba2026*"])


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"