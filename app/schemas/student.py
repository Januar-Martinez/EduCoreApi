from pydantic import BaseModel, EmailStr, field_validator


class StudentCreate(BaseModel):
    name: str
    email: EmailStr

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str):
        if not value.strip():
            raise ValueError("El nombre no puede estar vacío")
        return value.strip()


class StudentUpdate(BaseModel):
    name: str
    email: EmailStr
    status: bool


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    status: bool

    class Config:
        from_attributes = True