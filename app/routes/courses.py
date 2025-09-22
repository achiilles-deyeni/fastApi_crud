from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud, database

router = APIRouter(prefix="/courses", tags=["Courses"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/student/{student_id}", response_model=schemas.Course)
def create_course(student_id: int, course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db, course, student_id)

@router.get("/", response_model=list[schemas.Course])
def read_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)
