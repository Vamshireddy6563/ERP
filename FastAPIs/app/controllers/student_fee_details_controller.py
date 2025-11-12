from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.student_fee_details_model import StudentFeeDetails

def get_all_fees(db: Session):
    try:
        return db.query(StudentFeeDetails).all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Error fetching fees: {str(e)}")

def get_fee_by_id(db: Session, student_fee_id: int):
    try:
        fee = db.query(StudentFeeDetails).filter(StudentFeeDetails.student_fee_id == student_fee_id).first()
        if not fee:
            raise HTTPException(status_code=404, detail="Fee record not found")
        return fee
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Error fetching fee record: {str(e)}")

def create_fee_record(db: Session, fee_data):
    try:
        new_fee = StudentFeeDetails(**fee_data.dict())
        db.add(new_fee)
        db.commit()
        db.refresh(new_fee)
        return new_fee
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error creating fee record: {str(e)}")

def update_fee_record(db: Session, student_fee_id: int, fee_data):
    try:
        fee = db.query(StudentFeeDetails).filter(StudentFeeDetails.student_fee_id == student_fee_id).first()
        if not fee:
            raise HTTPException(status_code=404, detail="Fee record not found")

        for key, value in fee_data.dict(exclude_unset=True).items():
            setattr(fee, key, value)
        db.commit()
        db.refresh(fee)
        return fee
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error updating fee record: {str(e)}")

def delete_fee_record(db: Session, student_fee_id: int):
    try:
        fee = db.query(StudentFeeDetails).filter(StudentFeeDetails.student_fee_id == student_fee_id).first()
        if not fee:
            raise HTTPException(status_code=404, detail="Fee record not found")

        db.delete(fee)
        db.commit()
        return fee
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error deleting fee record: {str(e)}")
