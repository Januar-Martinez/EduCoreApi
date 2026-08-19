from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.course import (
    CourseCreate,
    CourseUpdate,
    CourseResponse
)
from app.services import course_service


router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)


@router.post(
    "/",
    response_model=CourseResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un nuevo curso"
)
def create_course(
    data: CourseCreate,
    db: Session = Depends(get_db)
):
    return course_service.create_course(
        db,
        data
    )


@router.get(
    "/",
    response_model=list[CourseResponse],
    summary="Listar todos los cursos"
)
def get_courses(
    db: Session = Depends(get_db)
):
    return course_service.get_all_courses(db)


@router.get(
    "/{course_id}",
    response_model=CourseResponse,
    summary="Obtener un curso por ID"
)
def get_course(
    course_id: int,
    db: Session = Depends(get_db)
):
    return course_service.get_course_by_id(
        db,
        course_id
    )


@router.put(
    "/{course_id}",
    response_model=CourseResponse,
    status_code=status.HTTP_200_OK,
    summary="Actualizar un curso"
)
def update_course(
    course_id: int,
    data: CourseUpdate,
    db: Session = Depends(get_db)
):
    return course_service.update_course(
        db,
        course_id,
        data
    )


@router.delete(
    "/{course_id}",
    status_code=status.HTTP_200_OK,
    summary="Eliminar un curso"
)
def delete_course(
    course_id: int,
    db: Session = Depends(get_db)
):
    return course_service.delete_course(
        db,
        course_id
    )