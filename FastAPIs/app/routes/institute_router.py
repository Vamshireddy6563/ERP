from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.institute_schema import InstituteCreate, InstituteResponse
from app.controllers import institute_controller

router = APIRouter(prefix="/institutes", tags=["InstituteMaster"])

@router.post("/", response_model=InstituteResponse)
def create_institute(institute: InstituteCreate, db: Session = Depends(get_db)):
    return institute_controller.create_institute(db, institute)

@router.get("/", response_model=list[InstituteResponse])
def get_all_institutes(db: Session = Depends(get_db)):
    return institute_controller.get_institutes(db)

@router.get("/{institute_id}", response_model=InstituteResponse)
def get_institute(institute_id: int, db: Session = Depends(get_db)):
    db_institute = institute_controller.get_institute(db, institute_id)
    if not db_institute:
        raise HTTPException(status_code=404, detail="Institute not found")
    return db_institute

@router.put("/{institute_id}", response_model=InstituteResponse)
def update_institute(institute_id: int, institute: InstituteCreate, db: Session = Depends(get_db)):
    db_institute = institute_controller.update_institute(db, institute_id, institute)
    if not db_institute:
        raise HTTPException(status_code=404, detail="Institute not found")
    return db_institute

@router.delete("/{institute_id}")
def delete_institute(institute_id: int, db: Session = Depends(get_db)):
    db_institute = institute_controller.delete_institute(db, institute_id)
    if not db_institute:
        raise HTTPException(status_code=404, detail="Institute not found")
    return {"message": "Institute deleted successfully"}
