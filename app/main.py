from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.adapters.persistence.mysql.config.database import Base, engine
from app.adapters.persistence.mysql import models  # noqa: F401
from app.domain.exceptions import DomainException
from app.entrypoints.rest.v1 import auth_controller, noticia_controller, user_controller

# Crea automáticamente las tablas en MySQL si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Gestión de Usuarios y Noticias - Arquitectura Hexagonal",
    description=(
        "Backend RESTful desarrollado con FastAPI, MySQL y Arquitectura Hexagonal.\n\n"
        "**Instrucciones de autenticación JWT:**\n"
        "1. Ejecuta `POST /api/v1/auth/login` con tus credenciales.\n"
        "2. Copia el valor de `access_token`.\n"
        "3. Haz clic en el botón **Authorize** arriba a la derecha y pega el token."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(DomainException)
async def domain_exception_handler(request: Request, exc: DomainException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "API Hexagonal FastAPI operativa. Documentación en /docs"}


app.include_router(auth_controller.router)
app.include_router(user_controller.router)
app.include_router(noticia_controller.router)