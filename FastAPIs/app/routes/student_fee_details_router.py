from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.controllers import student_fee_details_controller as controller
from app.database import get_db
from app.schemas.student_fee_details_schema import StudentFeeDetailsCreate, StudentFeeDetailsResponse

router = APIRouter(prefix="/student-fee", tags=["Student Fee Details"])

@router.get("/", response_model=list[StudentFeeDetailsResponse])
def get_all(db: Session = Depends(get_db)):
    return controller.get_all_fees(db)

@router.get("/{student_fee_id}", response_model=StudentFeeDetailsResponse)
def get_by_id(student_fee_id: int, db: Session = Depends(get_db)):
    fee = controller.get_fee_by_id(db, student_fee_id)
    if not fee:
        raise HTTPException(status_code=404, detail="Fee record not found")
    return fee

@router.post("/", response_model=StudentFeeDetailsResponse)
def create_fee(fee_data: StudentFeeDetailsCreate, db: Session = Depends(get_db)):
    return controller.create_fee_record(db, fee_data)

@router.put("/{student_fee_id}", response_model=StudentFeeDetailsResponse)
def update_fee(student_fee_id: int, fee_data: StudentFeeDetailsCreate, db: Session = Depends(get_db)):
    updated = controller.update_fee_record(db, student_fee_id, fee_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Fee record not found")
    return updated

@router.delete("/{student_fee_id}")
def delete_fee(student_fee_id: int, db: Session = Depends(get_db)):
    deleted = controller.delete_fee_record(db, student_fee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Fee record not found")
    return {"message": "Fee record deleted successfully"}
