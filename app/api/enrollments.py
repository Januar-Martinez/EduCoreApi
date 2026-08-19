from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.enrollment import (
    EnrollmentCreate,
    EnrollmentUpdate,
    EnrollmentResponse
)
from app.services import enrollment_service


router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)


@router.post(
    "/",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar una nueva inscripción"
)
def create_enrollment(
    data: EnrollmentCreate,
    db: Session = Depends(get_db)
):
    return enrollment_service.create_enrollment(
        db,
        data
    )


@router.get(
    "/",
    response_model=list[EnrollmentResponse],
    summary="Listar todas las inscripciones"
)
def get_enrollments(
    db: Session = Depends(get_db)
):
    return enrollment_service.get_all_enrollments(db)


@router.get(
    "/{enrollment_id}",
    response_model=EnrollmentResponse,
    summary="Obtener una inscripción por ID"
)
def get_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db)
):
    return enrollment_service.get_enrollment_by_id(
        db,
        enrollment_id
    )


@router.put(
    "/{enrollment_id}",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_200_OK,
    summary="Actualizar el progreso de una inscripción"
)
def update_enrollment(
    enrollment_id: int,
    data: EnrollmentUpdate,
    db: Session = Depends(get_db)
):
    return enrollment_service.update_enrollment(
        db,
        enrollment_id,
        data
    )


@router.delete(
    "/{enrollment_id}",
    status_code=status.HTTP_200_OK,
    summary="Eliminar una inscripción"
)
def delete_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db)
):
    return enrollment_service.delete_enrollment(
        db,
        enrollment_id
    )
