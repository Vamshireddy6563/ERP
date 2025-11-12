from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.schemas.fee_main_master_schema import FeeMainMasterCreate, FeeMainMasterUpdate
from app.models.fee_main_master_model import FeeMainMaster
from sqlalchemy.exc import SQLAlchemyError


def get_fee_main_masters(db: Session, skip: int = 0, limit: int = 100):
    try:
        return db.query(FeeMainMaster).offset(skip).limit(limit).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching fee main masters: {str(e)}"
        )


def get_fee_main_master_by_id(db: Session, master_id: int):
    try:
        fee_main = db.query(FeeMainMaster).filter(FeeMainMaster.fee_main_master_id == master_id).first()
        if not fee_main:
            raise HTTPException(status_code=404, detail="Fee Main Master not found")
        return fee_main
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching fee main master: {str(e)}"
        )


def create_fee_main_master(db: Session, fee_main: FeeMainMasterCreate):
    try:
        new_fee_main = FeeMainMaster(**fee_main.dict())
        db.add(new_fee_main)
        db.commit()
        db.refresh(new_fee_main)
        return new_fee_main
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating fee main master: {str(e)}"
        )


def update_fee_main_master(db: Session, master_id: int, fee_main: FeeMainMasterUpdate):
    try:
        db_fee_main = db.query(FeeMainMaster).filter(FeeMainMaster.fee_main_master_id == master_id).first()
        if not db_fee_main:
            raise HTTPException(status_code=404, detail="Fee Main Master not found")

        for key, value in fee_main.dict().items():
            setattr(db_fee_main, key, value)
        db.commit()
        db.refresh(db_fee_main)
        return db_fee_main
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating fee main master: {str(e)}"
        )


def delete_fee_main_master(db: Session, master_id: int):
    try:
        db_fee_main = db.query(FeeMainMaster).filter(FeeMainMaster.fee_main_master_id == master_id).first()
        if not db_fee_main:
            raise HTTPException(status_code=404, detail="Fee Main Master not found")

        db.delete(db_fee_main)
        db.commit()
        return True
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting fee main master: {str(e)}"
        )
