from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.society_schema import SocietyCreate, SocietyResponse
from app.controllers import society_controller

router = APIRouter(prefix="/societies", tags=["SocietyMaster"])

@router.post("/", response_model=SocietyResponse)
def create_society(society: SocietyCreate, db: Session = Depends(get_db)):
    return society_controller.create_society(db, society)

@router.get("/", response_model=list[SocietyResponse])
def get_all_societies(db: Session = Depends(get_db)):
    return society_controller.get_societies(db)

@router.get("/{society_id}", response_model=SocietyResponse)
def get_society(society_id: int, db: Session = Depends(get_db)):
    db_society = society_controller.get_society(db, society_id)
    if not db_society:
        raise HTTPException(status_code=404, detail="Society not found")
    return db_society

@router.put("/{society_id}", response_model=SocietyResponse)
def update_society(society_id: int, society: SocietyCreate, db: Session = Depends(get_db)):
    db_society = society_controller.update_society(db, society_id, society)
    if not db_society:
        raise HTTPException(status_code=404, detail="Society not found")
    return db_society

@router.delete("/{society_id}")
def delete_society(society_id: int, db: Session = Depends(get_db)):
    db_society = society_controller.delete_society(db, society_id)
    if not db_society:
        raise HTTPException(status_code=404, detail="Society not found")
    return {"message": "Society deleted successfully"}
