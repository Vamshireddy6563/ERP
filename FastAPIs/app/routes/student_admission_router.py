from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.student_admission_schema import StudentAdmissionCreate, StudentAdmissionUpdate, StudentAdmissionResponse
from app.controllers.student_admission_controller import (
    create_student_admission,
    get_student_admission,
    get_all_student_admissions,
    update_student_admission,
    delete_student_admission,
)

router = APIRouter(prefix="/student_admission", tags=["Student Admission"])

@router.get("/", response_model=List[StudentAdmissionResponse])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    students = get_all_student_admissions(db, skip, limit)
    if not students:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No students found")
    return students

@router.get("/{master_id}", response_model=StudentAdmissionResponse)
def read_student(master_id: int, db: Session = Depends(get_db)):
    student = get_student_admission(db, master_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return student

@router.post("/", response_model=StudentAdmissionResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentAdmissionCreate, db: Session = Depends(get_db)):
    created_student = create_student_admission(db, student)
    if not created_student:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Student creation failed")
    return created_student

@router.put("/{master_id}", response_model=StudentAdmissionResponse)
def update_student(master_id: int, student: StudentAdmissionUpdate, db: Session = Depends(get_db)):
    updated_student = update_student_admission(db, master_id, student)
    if not updated_student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return updated_student

@router.delete("/{master_id}", status_code=status.HTTP_200_OK)
def delete_student(master_id: int, db: Session = Depends(get_db)):
    deleted_student = delete_student_admission(db, master_id)
    if not deleted_student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return {"detail": "Student deleted successfully"}
