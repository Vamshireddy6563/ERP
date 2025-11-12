from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.section_model import SectionMaster
from app.schemas.section_schema import SectionCreate, SectionUpdate


def get_all_sections(db: Session):
    try:
        sections = db.query(SectionMaster).all()
        return sections
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {str(e)}"
        )


def get_section_by_id(db: Session, section_id: int):
    try:
        section = db.query(SectionMaster).filter(SectionMaster.section_id == section_id).first()
        if not section:
            raise HTTPException(status_code=404, detail="Section not found")
        return section
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching section: {str(e)}"
        )


def create_section(db: Session, section: SectionCreate):
    try:
        new_section = SectionMaster(**section.dict())
        db.add(new_section)
        db.commit()
        db.refresh(new_section)
        return new_section
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating section: {str(e)}"
        )


def update_section(db: Session, section_id: int, section_data: SectionUpdate):
    try:
        section = db.query(SectionMaster).filter(SectionMaster.section_id == section_id).first()
        if not section:
            raise HTTPException(status_code=404, detail="Section not found")

        for key, value in section_data.dict().items():
            setattr(section, key, value)
        db.commit()
        db.refresh(section)
        return section
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating section: {str(e)}"
        )


def delete_section(db: Session, section_id: int):
    try:
        section = db.query(SectionMaster).filter(SectionMaster.section_id == section_id).first()
        if not section:
            raise HTTPException(status_code=404, detail="Section not found")

        db.delete(section)
        db.commit()
        return {"message": "Section deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting section: {str(e)}"
        )
