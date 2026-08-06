from pydantic import BaseModel, field_validator


class InstructorCreate(BaseModel):
    name: str
    expertise: str

    @field_validator("name", "expertise")
    @classmethod
    def validate_fields(cls, value: str):
        if not value.strip():
            raise ValueError("El campo no puede estar vacío")
        return value.strip()


class InstructorUpdate(BaseModel):
    name: str
    expertise: str


class InstructorResponse(BaseModel):
    id: int
    name: str
    expertise: str

    class Config:
        from_attributes = True