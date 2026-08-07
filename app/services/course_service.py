from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.course import Course
from app.models.instructor import Instructor
from app.schemas.course import CourseCreate, CourseUpdate


def create_course(db: Session, data: CourseCreate) -> Course:

    instructor = (
        db.query(Instructor).filter(Instructor.id == data.instructor_id).first()
    )

    if not instructor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Instructor con id {data.instructor_id} no encontrado.",
        )

    course = Course(
        title=data.title,
        description=data.description,
        instructor_id=data.instructor_id,
        is_published=data.is_published,
    )

    db.add(course)
    db.commit()
    db.refresh(course)

    return course


def get_all_courses(db: Session) -> list[Course]:

    return db.query(Course).all()


def get_course_by_id(db: Session, course_id: int) -> Course:

    course = db.query(Course).filter(Course.id == course_id).first()

    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Curso con id {course_id} no encontrado.",
        )

    return course


def update_course(db: Session, course_id: int, data: CourseUpdate) -> Course:

    course = get_course_by_id(db, course_id)

    instructor = (
        db.query(Instructor).filter(Instructor.id == data.instructor_id).first()
    )

    if not instructor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Instructor con id {data.instructor_id} no encontrado.",
        )

    course.title = data.title
    course.description = data.description
    course.instructor_id = data.instructor_id
    course.is_published = data.is_published

    db.commit()
    db.refresh(course)

    return course


def delete_course(db: Session, course_id: int) -> dict:

    course = get_course_by_id(db, course_id)

    if course.enrollments:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                "No se puede eliminar el curso porque " "tiene estudiantes inscritos."
            ),
        )

    db.delete(course)
    db.commit()

    return {"message": (f"El curso '{course.title}' " "fue eliminado correctamente.")}
