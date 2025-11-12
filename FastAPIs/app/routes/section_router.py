from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.section_schema import SectionCreate, SectionUpdate, SectionOut
from app.controllers import section_controller

router = APIRouter(prefix="/sections", tags=["Sections"])

@router.get("/", response_model=list[SectionOut])
def get_sections(db: Session = Depends(get_db)):
    sections = section_controller.get_all_sections(db)
    if not sections:
        raise HTTPException(status_code=404, detail="No sections found")
    return sections

@router.get("/{section_id}", response_model=SectionOut)
def get_section(section_id: int, db: Session = Depends(get_db)):
    section = section_controller.get_section_by_id(db, section_id)
    if not section:
        raise HTTPException(status_code=404, detail="Section not found")
    return section

@router.post("/", response_model=SectionOut)
def create_section(section: SectionCreate, db: Session = Depends(get_db)):
    section = section_controller.create_section(db, section)
    if not section:
        raise HTTPException(status_code=400, detail="Section creation failed")
    return section

@router.put("/{section_id}", response_model=SectionOut)
def update_section(section_id: int, section: SectionUpdate, db: Session = Depends(get_db)):
    section = section_controller.update_section(db, section_id, section)
    if not section:
        raise HTTPException(status_code=404, detail="Section not found")
    return section

@router.delete("/{section_id}")
def delete_section(section_id: int, db: Session = Depends(get_db)):
    section = section_controller.delete_section(db, section_id)
    if not section:
        raise HTTPException(status_code=404, detail="Section not found")
    return {"detail": "Section deleted successfully"}
