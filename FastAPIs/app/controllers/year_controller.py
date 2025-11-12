from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.year_model import YearMaster
from app.schemas.year_schema import YearCreate, YearUpdate

def get_years(db: Session):
    try:
        return db.query(YearMaster).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching years: {str(e)}"
        )


def get_year_by_id(db: Session, year_id: int):
    try:
        year = db.query(YearMaster).filter(YearMaster.year_id == year_id).first()
        if not year:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Year with ID {year_id} not found"
            )
        return year
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching year by ID: {str(e)}"
        )


def create_year(db: Session, year: YearCreate):
    try:
        db_year = YearMaster(**year.dict())
        db.add(db_year)
        db.commit()
        db.refresh(db_year)
        return db_year
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating year: {str(e)}"
        )


def update_year(db: Session, year_id: int, year: YearUpdate):
    try:
        db_year = db.query(YearMaster).filter(YearMaster.year_id == year_id).first()
        if not db_year:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Year with ID {year_id} not found"
            )

        for key, value in year.dict().items():
            setattr(db_year, key, value)
        db.commit()
        db.refresh(db_year)
        return db_year
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating year: {str(e)}"
        )


def delete_year(db: Session, year_id: int):
    try:
        db_year = db.query(YearMaster).filter(YearMaster.year_id == year_id).first()
        if not db_year:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Year with ID {year_id} not found"
            )

        db.delete(db_year)
        db.commit()
        return {"message": f"Year with ID {year_id} deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting year: {str(e)}"
        )
