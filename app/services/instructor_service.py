from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.instructor import Instructor
from app.schemas.instructor import InstructorCreate, InstructorUpdate

def create_instructor(db: Session, data: InstructorCreate) -> Instructor:

    instructor = Instructor(name=data.name, expertise=data.expertise)

    db.add(instructor)
    db.commit()
    db.refresh(instructor)

    return instructor


def get_all_instructors(db: Session) -> list[Instructor]:

    return db.query(Instructor).all()


def get_instructor_by_id(db: Session, instructor_id: int) -> Instructor:

    instructor = db.query(Instructor).filter(Instructor.id == instructor_id).first()

    if not instructor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Instructor con id {instructor_id} no encontrado.",
        )

    return instructor


def update_instructor(
    db: Session, instructor_id: int, data: InstructorUpdate
) -> Instructor:

    instructor = get_instructor_by_id(db, instructor_id)

    instructor.name = data.name
    instructor.expertise = data.expertise

    db.commit()
    db.refresh(instructor)

    return instructor


def delete_instructor(db: Session, instructor_id: int) -> dict:

    instructor = get_instructor_by_id(db, instructor_id)

    if instructor.courses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                "No se puede eliminar el instructor porque " "tiene cursos asociados."
            ),
        )

    db.delete(instructor)
    db.commit()

    return {
        "message": (
            f"El instructor '{instructor.name}' " "fue eliminado correctamente."
        )
    }
