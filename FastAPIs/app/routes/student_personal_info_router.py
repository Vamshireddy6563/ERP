from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.student_personal_info_schema import StudentCreate, StudentResponse, StudentUpdate
from app.controllers import student_personal_info_controller as student_controller

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return student_controller.create_student(db, student)

@router.get("/", response_model=List[StudentResponse])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return student_controller.get_students(db, skip=skip, limit=limit)

@router.get("/{student_id}", response_model=StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db)):
    return student_controller.get_student_by_id(db, student_id)

@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    return student_controller.update_student(db, student_id, student)

@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    return student_controller.delete_student(db, student_id)

@router.get("/{student_id}/full-details")
def fetch_full_student_details(student_id: int, db: Session = Depends(get_db)):
    return student_controller.get_full_student_details(db, student_id)