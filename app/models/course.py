from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.db.database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(String(500))
    instructor_id = Column(Integer, ForeignKey("instructors.id"), nullable=False)
    is_published = Column(Boolean, default=False, nullable=False)

    instructor = relationship("Instructor", back_populates="courses")

    enrollments = relationship("Enrollment", back_populates="course")
