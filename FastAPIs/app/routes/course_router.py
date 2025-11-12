from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.course_schema import CourseCreate, CourseResponse, CourseWithDetails
from app.controllers import course_controller as course_ctrl


router = APIRouter(prefix="/courses", tags=["Course Master"])



@router.get("/", response_model=List[CourseResponse])
def list_courses(db: Session = Depends(get_db)):
    return course_ctrl.get_all_courses(db)

@router.get("/with-details", response_model=List[CourseWithDetails])
def list_courses_with_details(db: Session = Depends(get_db)):
    return course_ctrl.get_courses_with_details(db)

@router.get("/{course_id}", response_model=CourseResponse)
def retrieve_course(course_id: int, db: Session = Depends(get_db)):
    return course_ctrl.get_course_by_id(db, course_id)

@router.post("/", response_model=CourseResponse)
def add_course(course: CourseCreate, db: Session = Depends(get_db)):
    return course_ctrl.create_course(db, course)

@router.put("/{course_id}", response_model=CourseResponse)
def modify_course(course_id: int, updated: CourseCreate, db: Session = Depends(get_db)):
    return course_ctrl.update_course(db, course_id, updated)

@router.delete("/{course_id}")
def remove_course(course_id: int, db: Session = Depends(get_db)):
    success = course_ctrl.delete_course(db, course_id)
    if success:
        return {"message": "Course deleted successfully"}
    raise HTTPException(status_code=500, detail="Failed to delete course")