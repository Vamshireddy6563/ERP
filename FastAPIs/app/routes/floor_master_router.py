from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.floor_master_schema import FloorMasterCreate, FloorMasterOut, FloorMasterUpdate
from app.controllers.floor_master_controller import get_all, get_by_id, create, update, delete

router = APIRouter(prefix="/floormaster", tags=["FloorMaster"])


@router.get("/", response_model=List[FloorMasterOut])
def list_all(db: Session = Depends(get_db)):
    records = get_all(db)
    if not records:
        raise HTTPException(status_code=404, detail="No records found")
    return records


@router.get("/{id}", response_model=FloorMasterOut)
def get_one(id: int, db: Session = Depends(get_db)):
    record = get_by_id(db, id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


@router.post("/", response_model=FloorMasterOut)
def create_record(obj: FloorMasterCreate, db: Session = Depends(get_db)):
    return create(db, obj)


@router.put("/{id}", response_model=FloorMasterOut)
def update_record(id: int, obj: FloorMasterUpdate, db: Session = Depends(get_db)):
    record = update(db, id, obj)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


@router.delete("/{id}")
def delete_record(id: int, db: Session = Depends(get_db)):
    success = delete(db, id)
    if not success:
        raise HTTPException(status_code=404, detail="Record not found or cannot be deleted")
    return {"message": "Record deleted successfully"}
