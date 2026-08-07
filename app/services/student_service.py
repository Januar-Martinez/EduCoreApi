from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate


def create_student(db: Session, data: StudentCreate) -> Student:
    existing = db.query(Student).filter(Student.email == data.email).first()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Ya existe un estudiante con el email '{data.email}'.",
        )

    student = Student(name=data.name, email=data.email, status=True)

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def get_all_students(db: Session) -> list[Student]:
    return db.query(Student).all()


def get_student_by_id(db: Session, student_id: int) -> Student:
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Estudiante con id {student_id} no encontrado.",
        )

    return student


def update_student(db: Session, student_id: int, data: StudentUpdate) -> Student:

    student = get_student_by_id(db, student_id)

    existing = (
        db.query(Student)
        .filter(Student.email == data.email, Student.id != student_id)
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe otro estudiante con ese email.",
        )

    student.name = data.name
    student.email = data.email
    student.status = data.status

    db.commit()
    db.refresh(student)

    return student


def deactivate_student(db: Session, student_id: int) -> dict:

    student = get_student_by_id(db, student_id)

    if not student.status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El estudiante ya se encuentra desactivado.",
        )

    student.status = False

    db.commit()

    return {"message": f"El estudiante '{student.name}' fue desactivado correctamente."}


def activate_student(db: Session, student_id: int) -> dict:

    student = get_student_by_id(db, student_id)

    if student.status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El estudiante ya se encuentra activo.",
        )

    student.status = True

    db.commit()

    return {"message": f"El estudiante '{student.name}' fue activado correctamente."}
