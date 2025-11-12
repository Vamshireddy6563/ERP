from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.hostel_schema import HostelCreate, HostelOut
from app.controllers import hostel_controller

router = APIRouter(prefix="/hostel", tags=["Hostel"])

@router.post("/", response_model=HostelOut)
def create_hostel(hostel: HostelCreate, db: Session = Depends(get_db)):
    return hostel_controller.create_hostel(db, hostel)

@router.get("/{hostel_id}", response_model=HostelOut)
def get_hostel(hostel_id: int, db: Session = Depends(get_db)):
    hostel = hostel_controller.get_hostel(db, hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    return hostel

@router.get("/", response_model=List[HostelOut])
def list_hostels(db: Session = Depends(get_db)):
    return hostel_controller.list_hostels(db)

@router.put("/{hostel_id}", response_model=HostelOut)
def update_hostel(hostel_id: int, hostel_update: HostelCreate, db: Session = Depends(get_db)):
    hostel = hostel_controller.update_hostel(db, hostel_id, hostel_update)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    return hostel

@router.delete("/{hostel_id}", response_model=dict)
def delete_hostel(hostel_id: int, db: Session = Depends(get_db)):
    hostel = hostel_controller.delete_hostel(db, hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    return {"message": f"Hostel with id {hostel_id} deleted successfully"}

