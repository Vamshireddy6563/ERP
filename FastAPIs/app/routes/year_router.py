from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.year_schema import YearCreate, YearOut, YearUpdate
from app.controllers  import year_controller

router = APIRouter(prefix="/years", tags=["Year_Master"])

@router.get("/", response_model=List[YearOut])
def list_years(db: Session = Depends(get_db)):
    return year_controller.get_years(db)

@router.get("/{year_id}", response_model=YearOut)
def get_year(year_id: int, db: Session = Depends(get_db)):
    db_year = year_controller.get_year_by_id(db, year_id)
    if not db_year:
        raise HTTPException(status_code=404, detail="Year not found")
    return db_year

@router.post("/", response_model=YearOut)
def create_year(year: YearCreate, db: Session = Depends(get_db)):
    return year_controller.create_year(db, year)

@router.put("/{year_id}", response_model=YearOut)
def update_year(year_id: int, year: YearUpdate, db: Session = Depends(get_db)):
    db_year = year_controller.update_year(db, year_id, year)
    if not db_year:
        raise HTTPException(status_code=404, detail="Year not found")
    return db_year

@router.delete("/{year_id}")
def delete_year(year_id: int, db: Session = Depends(get_db)):
    db_year = year_controller.delete_year(db, year_id)
    if not db_year:
        raise HTTPException(status_code=404, detail="Year not found")
    return {"message": "Year deleted successfully"}
