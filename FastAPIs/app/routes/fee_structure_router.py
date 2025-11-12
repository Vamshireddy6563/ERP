from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.fee_structure_schema import FeeStructureCreate, FeeStructureResponse, FeeStructureFullDetailOut
from app.controllers.fee_structure_controller import (
    get_all_structures,
    get_structure_by_id,
    create_structure,
    update_structure,
    delete_structure,
    get_fee_structure_full_details
)
from app.database import get_db

router = APIRouter(prefix="/fee_structure", tags=["Fee Structure"])


@router.post("/", response_model=FeeStructureResponse, status_code=201)
def create_fee_structure(data: FeeStructureCreate, db: Session = Depends(get_db)):
    return create_structure(db, data)


@router.get("/", response_model=List[FeeStructureResponse])
def get_all_fee_structures(db: Session = Depends(get_db)):
    return get_all_structures(db)

@router.get("/details/full", response_model=List[FeeStructureFullDetailOut])
def get_fee_structure_details(db: Session = Depends(get_db)):
    return get_fee_structure_full_details(db)

@router.get("/{structure_id}", response_model=FeeStructureResponse)
def get_fee_structure(structure_id: int, db: Session = Depends(get_db)):
    structure = get_structure_by_id(db, structure_id)
    if not structure:
        raise HTTPException(status_code=404, detail="Fee Structure not found")
    return structure


@router.put("/{structure_id}", response_model=FeeStructureResponse)
def update_fee_structure(structure_id: int, data: FeeStructureCreate, db: Session = Depends(get_db)):
    updated = update_structure(db, structure_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Fee Structure not found")
    return updated


@router.delete("/{structure_id}", status_code=204)
def delete_fee_structure(structure_id: int, db: Session = Depends(get_db)):
    deleted = delete_structure(db, structure_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Fee Structure not found")
    return {"message": "Fee Structure deleted successfully"}

