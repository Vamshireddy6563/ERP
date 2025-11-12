from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.academic_to_comp_map_model import AcademicToCompMap
from app.schemas.academic_to_comp_map_schema import AcademicToCompMapCreate, AcademicToCompMapUpdate


def get_all(db: Session):
    try:
        return db.query(AcademicToCompMap).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error while fetching all records: {str(e)}"
        )


def get_by_id(db: Session, id: int):
    try:
        record = db.query(AcademicToCompMap).filter(AcademicToCompMap.id == id).first()
        if not record:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
        return record
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching record by ID: {str(e)}"
        )


def create(db: Session, obj_in: AcademicToCompMapCreate):
    try:
        db_obj = AcademicToCompMap(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating record: {str(e)}"
        )


def update(db: Session, id: int, obj_in: AcademicToCompMapUpdate):
    try:
        db_obj = db.query(AcademicToCompMap).filter(AcademicToCompMap.id == id).first()
        if not db_obj:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")

        for key, value in obj_in.dict().items():
            setattr(db_obj, key, value)

        db.commit()
        db.refresh(db_obj)
        return db_obj
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating record: {str(e)}"
        )


def delete(db: Session, id: int):
    try:
        db_obj = db.query(AcademicToCompMap).filter(AcademicToCompMap.id == id).first()
        if not db_obj:
            raise HTTPException(status_code=404, detail="Record not found")

        db.delete(db_obj)
        db.commit()
        return {"message": "Record deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting record: {str(e)}"
        )
