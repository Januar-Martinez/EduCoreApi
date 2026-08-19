from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.student import (
    StudentCreate,
    StudentUpdate,
    StudentResponse
)
from app.services import student_service


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un nuevo estudiante"
)
def create_student(
    data: StudentCreate,
    db: Session = Depends(get_db)
):
    return student_service.create_student(db, data)


@router.get(
    "/",
    response_model=list[StudentResponse],
    summary="Listar todos los estudiantes"
)
def get_students(
    db: Session = Depends(get_db)
):
    return student_service.get_all_students(db)


@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Obtener un estudiante por ID"
)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return student_service.get_student_by_id(
        db,
        student_id
    )


@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
    summary="Actualizar un estudiante"
)
def update_student(
    student_id: int,
    data: StudentUpdate,
    db: Session = Depends(get_db)
):
    return student_service.update_student(
        db,
        student_id,
        data
    )


@router.patch(
    "/{student_id}/deactivate",
    status_code=status.HTTP_200_OK,
    summary="Desactivar un estudiante"
)
def deactivate_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return student_service.deactivate_student(
        db,
        student_id
    )

@router.patch(
    "/{student_id}/activate",
    status_code=status.HTTP_200_OK,
    summary="Activar un estudiante"
)
def activate_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return student_service.activate_student(
        db,
        student_id
    )
