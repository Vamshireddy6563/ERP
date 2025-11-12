from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.student_personal_info_model  import StudentPersonalInfo
from app.models.student_admission_model import StudentAdmission
from app.models.student_fee_details_model import StudentFeeDetails
from app.schemas.student_personal_info_schema import StudentCreate, StudentUpdate

def create_student(db: Session, student: StudentCreate):
    new_student = StudentPersonalInfo(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(StudentPersonalInfo).offset(skip).limit(limit).all()

def get_student_by_id(db: Session, student_id: int):
    student = db.query(StudentPersonalInfo).filter(StudentPersonalInfo.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

def update_student(db: Session, student_id: int, student_data: StudentUpdate):
    student = get_student_by_id(db, student_id)
    for key, value in student_data.dict().items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student

def delete_student(db: Session, student_id: int):
    student = get_student_by_id(db, student_id)
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}

def get_full_student_details(db: Session, student_id: int):
    try:
        # Get personal details
        personal = db.query(StudentPersonalInfo).filter(StudentPersonalInfo.student_id == student_id).first()
        if not personal:
            raise HTTPException(status_code=404, detail="Student personal details not found")

        # Get admission details
        admission = db.query(StudentAdmission).filter(StudentAdmission.student_id == student_id).first()

        # Get fee details (list)
        fees = db.query(StudentFeeDetails).filter(StudentFeeDetails.student_id == student_id).all()

        # Build combined response
        response = {
            "student_id": student_id,
            "personal_details": personal.__dict__,
            "admission_details": admission.__dict__ if admission else None,
            "fee_details": [fee.__dict__ for fee in fees]
        }

        # Remove private SQLAlchemy attributes
        for key in list(response["personal_details"].keys()):
            if key.startswith("_sa_instance_state"):
                del response["personal_details"][key]
        if admission:
            for key in list(response["admission_details"].keys()):
                if key.startswith("_sa_instance_state"):
                    del response["admission_details"][key]
        for fee in response["fee_details"]:
            for key in list(fee.keys()):
                if key.startswith("_sa_instance_state"):
                    del fee[key]

        return response

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {str(e)}"
        )