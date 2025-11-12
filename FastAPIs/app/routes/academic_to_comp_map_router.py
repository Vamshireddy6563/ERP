from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.academic_to_comp_map_schema import AcademicToCompMapCreate, AcademicToCompMapOut, AcademicToCompMapUpdate
from app.controllers import academic_to_comp_map_controller as academictocompmap 

router = APIRouter(prefix="/academictocompmap", tags=["AcademicToCompMap"])

@router.get("/", response_model=List[AcademicToCompMapOut])
def list_all(db: Session = Depends(get_db)):
    return academictocompmap.get_all(db)

@router.get("/{id}", response_model=AcademicToCompMapOut)
def get_one(id: int, db: Session = Depends(get_db)):
    db_obj = academictocompmap.get_by_id(db, id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Record not found")
    return db_obj

@router.post("/", response_model=AcademicToCompMapOut)
def create_record(obj: AcademicToCompMapCreate, db: Session = Depends(get_db)):
    return academictocompmap.create(db, obj)

@router.put("/{id}", response_model=AcademicToCompMapOut)
def update_record(id: int, obj: AcademicToCompMapUpdate, db: Session = Depends(get_db)):
    db_obj = academictocompmap.update(db, id, obj)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Record not found")
    return db_obj

@router.delete("/{id}")
def delete_record(id: int, db: Session = Depends(get_db)):
    db_obj = academictocompmap.delete(db, id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Record not found")
    return {"message": "Record deleted successfully"}