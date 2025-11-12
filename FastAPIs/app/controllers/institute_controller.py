from sqlalchemy.orm import Session
from app.models.institute_model import InstituteMaster
from app.schemas.institute_schema import InstituteCreate
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

def create_institute(db: Session, institute: InstituteCreate):
    try:
        db_institute = InstituteMaster(**institute.dict())
        db.add(db_institute)
        db.commit()
        db.refresh(db_institute)
        return db_institute
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating institute: {str(e)}"
        )


def get_institutes(db: Session):
    try:
        return db.query(InstituteMaster).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching institutes: {str(e)}"
        )


def get_institute(db: Session, institute_id: int):
    try:
        return db.query(InstituteMaster).filter(InstituteMaster.id == institute_id).first()
    except SQLAlchemyError as e:
       raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching institute by ID: {str(e)}"
        )


def update_institute(db: Session, institute_id: int, institute: InstituteCreate):
    try:
        db_institute = db.query(InstituteMaster).filter(InstituteMaster.id == institute_id).first()
        if db_institute:
            for key, value in institute.dict().items():
                setattr(db_institute, key, value)
            db.commit()
            db.refresh(db_institute)
        return db_institute
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating institute: {str(e)}"
        )


def delete_institute(db: Session, institute_id: int):
    try:
        db_institute = db.query(InstituteMaster).filter(InstituteMaster.id == institute_id).first()
        if db_institute:
            db.delete(db_institute)
            db.commit()
        return db_institute
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting institute: {str(e)}"
        )
