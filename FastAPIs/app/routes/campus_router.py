from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.campus_schema import CampusCreate, CampusOut
from app.schemas.hostel_schema import HostelCreate, HostelOut
from app.controllers import campus_controller
from app.schemas.campus_schema import CampusDetailOut

router = APIRouter(prefix="/campus", tags=["Campus"])

@router.post("/", response_model=CampusOut)
def create_campus(campus: CampusCreate, db: Session = Depends(get_db)):
    return campus_controller.create_campus(db, campus)


@router.get("/details", response_model=List[CampusDetailOut])
def get_campus_details(db: Session = Depends(get_db)):
    return campus_controller.list_campus_details(db)

@router.get("/{campus_id}", response_model=CampusOut)
def get_campus(campus_id: int, db: Session = Depends(get_db)):
    campus = campus_controller.get_campus(db, campus_id)
    if not campus:
        raise HTTPException(status_code=404, detail="Campus not found")
    return campus 

@router.get("/", response_model=List[CampusOut])
def list_campuses(db: Session = Depends(get_db)):
    return campus_controller.list_campuses(db)

@router.put("/{campus_id}", response_model=CampusOut)
def update_campus(campus_id: int, campus_update: CampusCreate, db: Session = Depends(get_db)):
    campus = campus_controller.update_campus(db, campus_id, campus_update)
    if not campus:
        raise HTTPException(status_code=404, detail="Campus not found")
    return campus

@router.delete("/{campus_id}", response_model=dict)
def delete_campus(campus_id: int, db: Session = Depends(get_db)):
    campus = campus_controller.delete_campus(db, campus_id)
    if not campus:
        raise HTTPException(status_code=404, detail="Campus not found")
    return {"message": f"Campus with id {campus_id} deleted successfully"}
