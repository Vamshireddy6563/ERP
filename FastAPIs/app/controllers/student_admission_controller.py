from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.student_admission_model import StudentAdmission
from app.schemas.student_admission_schema import StudentAdmissionCreate, StudentAdmissionUpdate

def create_student_admission(db: Session, student: StudentAdmissionCreate):
    try:
        db_student = StudentAdmission(**student.dict())
        db.add(db_student)
        db.commit()
        db.refresh(db_student)
        return db_student
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating student admission: {str(e)}"
        )

def get_student_admission(db: Session, master_id: int):
    try:
        return db.query(StudentAdmission).filter(StudentAdmission.master_id == master_id).first()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching student admission: {str(e)}"
        )

def get_all_student_admissions(db: Session, skip: int = 0, limit: int = 100):
    try:
        return db.query(StudentAdmission).offset(skip).limit(limit).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching student admissions: {str(e)}"
        )

def update_student_admission(db: Session, master_id: int, student: StudentAdmissionUpdate):
    try:
        db_student = get_student_admission(db, master_id)
        if db_student:
            for key, value in student.dict().items():
                setattr(db_student, key, value)
            db.commit()
            db.refresh(db_student)
        return db_student
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating student admission: {str(e)}"
        )

def delete_student_admission(db: Session, master_id: int):
    try:
        db_student = get_student_admission(db, master_id)
        if db_student:
            db.delete(db_student)
            db.commit()
        return db_student
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting student admission: {str(e)}"
        )
