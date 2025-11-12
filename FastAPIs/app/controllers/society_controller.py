from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.models.society_model import SocietyMaster
from app.schemas.society_schema import SocietyCreate
from fastapi import HTTPException, status

def create_society(db: Session, society: SocietyCreate):
    try:
        db_society = SocietyMaster(**society.dict())
        db.add(db_society)
        db.commit()
        db.refresh(db_society)
        return db_society
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating society: {str(e)}"
        )


def get_societies(db: Session):
    try:
        return db.query(SocietyMaster).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching societies: {str(e)}"
        )


def get_society(db: Session, society_id: int):
    try:
        return db.query(SocietyMaster).filter(SocietyMaster.id == society_id).first()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching society by ID: {str(e)}"
        )


def update_society(db: Session, society_id: int, society: SocietyCreate):
    try:
        db_society = db.query(SocietyMaster).filter(SocietyMaster.id == society_id).first()
        if db_society:
            for key, value in society.dict().items():
                setattr(db_society, key, value)
            db.commit()
            db.refresh(db_society)
        return db_society
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating society: {str(e)}"
        )


def delete_society(db: Session, society_id: int):
    try:
        db_society = db.query(SocietyMaster).filter(SocietyMaster.id == society_id).first()
        if db_society:
            db.delete(db_society)
            db.commit()
        return db_society
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting society: {str(e)}"
        )
