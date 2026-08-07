from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.enrollment import Enrollment
from app.models.student import Student
from app.models.course import Course
from app.schemas.enrollment import EnrollmentCreate, EnrollmentUpdate

def create_enrollment(db: Session, data: EnrollmentCreate) -> Enrollment:

    student = db.query(Student).filter(Student.id == data.student_id).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Estudiante con id {data.student_id} no encontrado.",
        )

    if not student.status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El estudiante se encuentra desactivado.",
        )

    course = db.query(Course).filter(Course.id == data.course_id).first()

    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Curso con id {data.course_id} no encontrado.",
        )

    if not course.is_published:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Solo se permiten inscripciones en cursos publicados.",
        )

    existing = (
        db.query(Enrollment)
        .filter(
            Enrollment.student_id == data.student_id,
            Enrollment.course_id == data.course_id,
        )
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El estudiante ya está inscrito en este curso.",
        )

    enrollment = Enrollment(
        student_id=data.student_id, course_id=data.course_id, progress_percentage=0
    )

    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)

    return enrollment


def get_all_enrollments(db: Session) -> list[Enrollment]:

    return db.query(Enrollment).all()


def get_enrollment_by_id(db: Session, enrollment_id: int) -> Enrollment:

    enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()

    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Inscripción con id {enrollment_id} no encontrada.",
        )

    return enrollment


def update_enrollment(
    db: Session, enrollment_id: int, data: EnrollmentUpdate
) -> Enrollment:

    enrollment = get_enrollment_by_id(db, enrollment_id)

    if data.progress_percentage < 0 or data.progress_percentage > 100:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El progreso debe estar entre 0 y 100.",
        )

    enrollment.progress_percentage = data.progress_percentage

    db.commit()
    db.refresh(enrollment)

    return enrollment


def delete_enrollment(db: Session, enrollment_id: int) -> dict:

    enrollment = get_enrollment_by_id(db, enrollment_id)

    db.delete(enrollment)
    db.commit()

    return {"message": "Inscripción eliminada correctamente."}
