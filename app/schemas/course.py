from pydantic import BaseModel, field_validator


class CourseCreate(BaseModel):
    title: str
    description: str
    instructor_id: int
    is_published: bool = False

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str):
        if not value.strip():
            raise ValueError("El título no puede estar vacío")
        return value.strip()


class CourseUpdate(BaseModel):
    title: str
    description: str
    instructor_id: int
    is_published: bool


class CourseResponse(BaseModel):
    id: int
    title: str
    description: str
    instructor_id: int
    is_published: bool

    class Config:
        from_attributes = True