from app.db.database import engine, Base
from app.models import student, instructor, course, Enrollment


def init_db():
    Base.metadata.create_all(bind=engine)