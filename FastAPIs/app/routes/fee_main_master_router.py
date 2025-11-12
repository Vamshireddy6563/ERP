from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.fee_main_master_schema import (
    FeeMainMasterCreate,
    FeeMainMasterUpdate,
    FeeMainMasterResponse
)
from app.controllers.fee_main_master_controller import (
    create_fee_main_master,
    get_fee_main_masters,
    get_fee_main_master_by_id,
    update_fee_main_master,
    delete_fee_main_master
)
from app.database import get_db

router = APIRouter(prefix="/feemainmaster", tags=["Fee Main Master"])

@router.post("/", response_model=FeeMainMasterResponse)
def create_fee_main(fee_main: FeeMainMasterCreate, db: Session = Depends(get_db)):
    return create_fee_main_master(db, fee_main)

@router.get("/", response_model=List[FeeMainMasterResponse])
def read_fee_mains(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_fee_main_masters(db, skip=skip, limit=limit)

@router.get("/{master_id}", response_model=FeeMainMasterResponse)
def read_fee_main(master_id: int, db: Session = Depends(get_db)):
    db_fee_main = get_fee_main_master_by_id(db, master_id)
    if not db_fee_main:
        raise HTTPException(status_code=404, detail="Fee Main Master not found")
    return db_fee_main

@router.put("/{master_id}", response_model=FeeMainMasterResponse)
def update_fee_main(master_id: int, fee_main: FeeMainMasterUpdate, db: Session = Depends(get_db)):
    db_fee_main = update_fee_main_master(db, master_id, fee_main)
    if not db_fee_main:
        raise HTTPException(status_code=404, detail="Fee Main Master not found")
    return db_fee_main

@router.delete("/{master_id}", response_model=dict)
def delete_fee_main(master_id: int, db: Session = Depends(get_db)):
    db_fee_main = delete_fee_main_master(db, master_id)
    if not db_fee_main:
        raise HTTPException(status_code=404, detail="Fee Main Master not found")
    return {"detail": "Fee Main Master deleted successfully"}
