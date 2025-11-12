from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.fee_master_schema import FeeMasterCreate, FeeMasterUpdate, FeeMasterResponse
from app.controllers.fee_master_controller import create_fee_master, get_fee_master, get_fee_master_by_id, delete_fee_master, update_fee_master, get_fee_master_details
from app.database import get_db

router = APIRouter(prefix="/feemaster", tags=["Fee Master"])

@router.post("/", response_model=FeeMasterResponse)
def create_fee(fee: FeeMasterCreate, db: Session = Depends(get_db)):
    return create_fee_master(db, fee)

@router.get("/", response_model=List[FeeMasterResponse])
def read_fees(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_fee_master(db, skip=skip, limit=limit)

from app.schemas.fee_master_schema import FeeMasterDetailResponse

@router.get("/details", response_model=List[FeeMasterDetailResponse])
def fee_master_details(db: Session = Depends(get_db)):
    return get_fee_master_details(db)

@router.get("/{fee_id}", response_model=FeeMasterResponse)
def read_fee(fee_id: int, db: Session = Depends(get_db)):
    db_fee = get_fee_master_by_id(db, fee_id)
    if not db_fee:
        raise HTTPException(status_code=404, detail="Fee not found")
    return db_fee


@router.put("/{fee_id}", response_model=FeeMasterResponse)
def update_fee(fee_id: int, fee: FeeMasterUpdate, db: Session = Depends(get_db)):
    db_fee = update_fee_master(db, fee_id, fee)
    if not db_fee:
        raise HTTPException(status_code=404, detail="Fee not found")
    return db_fee

@router.delete("/{fee_id}", response_model=dict)
def delete_fee(fee_id: int, db: Session = Depends(get_db)):
    db_fee = delete_fee_master(db, fee_id)
    if not db_fee:
        raise HTTPException(status_code=404, detail="Fee not found")
    return {"detail": "Fee deleted successfully"}
