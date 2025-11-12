from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.models.hostel_model import HostelMaster
from app.schemas.hostel_schema import HostelCreate

def create_hostel(db: Session, hostel: HostelCreate):
    try:
        db_hostel = HostelMaster(**hostel.dict())
        db.add(db_hostel)
        db.commit()
        db.refresh(db_hostel)
        return db_hostel
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating hostel: {str(e)}"
        )

def get_hostel(db: Session, hostel_id: int):
    try:
        hostel = db.query(HostelMaster).filter(HostelMaster.hostel_id == hostel_id).first()
        if not hostel:
            raise HTTPException(status_code=404, detail="Hostel not found")
        return hostel
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching hostel: {str(e)}"
        )

def list_hostels(db: Session):
    try:
        return db.query(HostelMaster).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching hostels: {str(e)}"
        )

def update_hostel(db: Session, hostel_id: int, hostel_update: HostelCreate):
    try:
        hostel = get_hostel(db, hostel_id)
        for key, value in hostel_update.dict().items():
            setattr(hostel, key, value)
        db.commit()
        db.refresh(hostel)
        return hostel
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating hostel: {str(e)}"
        )

def delete_hostel(db: Session, hostel_id: int):
    try:
        hostel = get_hostel(db, hostel_id)
        db.delete(hostel)
        db.commit()
        return hostel
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting hostel: {str(e)}"
        )
