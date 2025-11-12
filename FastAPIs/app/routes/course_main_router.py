from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.controllers import course_main_controller
from app.schemas import course_main_schema as schemas

router = APIRouter(prefix="/courses_main", tags=["CoursesMain"])

@router.get("/", response_model=list[schemas.CourseMainOut])
def read_courses(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return course_main_controller.get_all_courses(db, skip, limit)

@router.get("/{course_id}", response_model=schemas.CourseMainOut)
def read_course(course_id: int, db: Session = Depends(get_db)):
    db_course = course_main_controller.get_course_by_id(db, course_id)
    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course

@router.post("/", response_model=schemas.CourseMainOut)
def create_course(course: schemas.CourseMainCreate, db: Session = Depends(get_db)):
    return course_main_controller.create_course(db, course)

@router.put("/{course_id}", response_model=schemas.CourseMainOut)
def update_course(course_id: int, course: schemas.CourseMainUpdate, db: Session = Depends(get_db)):
    db_course = course_main_controller.update_course(db, course_id, course)
    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course

@router.delete("/{course_id}", response_model=dict)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    db_course = course_main_controller.delete_course(db, course_id)
    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"detail": "Course Main deleted successfully"}
