from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.instructor import (
    InstructorCreate,
    InstructorUpdate,
    InstructorResponse
)
from app.services import instructor_service


router = APIRouter(
    prefix="/instructors",
    tags=["Instructors"]
)


@router.post(
    "/",
    response_model=InstructorResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un nuevo instructor"
)
def create_instructor(
    data: InstructorCreate,
    db: Session = Depends(get_db)
):
    return instructor_service.create_instructor(
        db,
        data
    )


@router.get(
    "/",
    response_model=list[InstructorResponse],
    summary="Listar todos los instructores"
)
def get_instructors(
    db: Session = Depends(get_db)
):
    return instructor_service.get_all_instructors(db)


@router.get(
    "/{instructor_id}",
    response_model=InstructorResponse,
    summary="Obtener un instructor por ID"
)
def get_instructor(
    instructor_id: int,
    db: Session = Depends(get_db)
):
    return instructor_service.get_instructor_by_id(
        db,
        instructor_id
    )


@router.put(
    "/{instructor_id}",
    response_model=InstructorResponse,
    status_code=status.HTTP_200_OK,
    summary="Actualizar un instructor"
)
def update_instructor(
    instructor_id: int,
    data: InstructorUpdate,
    db: Session = Depends(get_db)
):
    return instructor_service.update_instructor(
        db,
        instructor_id,
        data
    )


@router.delete(
    "/{instructor_id}",
    status_code=status.HTTP_200_OK,
    summary="Eliminar un instructor"
)
def delete_instructor(
    instructor_id: int,
    db: Session = Depends(get_db)
):
    return instructor_service.delete_instructor(
        db,
        instructor_id
    )
