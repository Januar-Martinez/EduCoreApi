from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from app.config import settings
from app.db.init_db import init_db
from app.api import (
    students,
    instructors,
    courses,
    enrollments
)

app = FastAPI(
    title=settings.APP_NAME,
    description="""
API RESTful para gestionar estudiantes, instructores,
cursos e inscripciones.

## Funcionalidades

- 👨‍🎓 Gestión de estudiantes
- 👨‍🏫 Gestión de instructores
- 📘 Gestión de cursos
- 📝 Gestión de inscripciones
""",
    version="1.0.0",
)

# CORS - Desarrollo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


init_db()


app.include_router(students.router)
app.include_router(instructors.router)
app.include_router(courses.router)
app.include_router(enrollments.router)



@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "detail": "Error de validación en los datos enviados",
            "errors": exc.errors()
        }
    )


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(
    request: Request,
    exc: SQLAlchemyError
):
    return JSONResponse(
        status_code=500,
        content={
            "detail": (
                "Error interno en la base de datos. "
                "Intenta más tarde."
            )
        }
    )


@app.exception_handler(Exception)
async def generic_exception_handler(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "detail": (
                "Error interno del servidor. "
                "Intenta más tarde."
            )
        }
    )


@app.get(
    "/",
    tags=["Root"],
    summary="Bienvenida y estado de la API"
)
def root():
    return {
        "message": f"Bienvenido a {settings.APP_NAME}",
        "status": "running",
        "environment": settings.APP_ENV,
        "docs": "/docs",
        "redoc": "/redoc"
    }
