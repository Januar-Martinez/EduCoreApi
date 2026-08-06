from datetime import datetime
from pydantic import BaseModel, Field


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class EnrollmentUpdate(BaseModel):
    progress_percentage: int = Field(ge=0, le=100)


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime
    progress_percentage: int

    class Config:
        from_attributes = True