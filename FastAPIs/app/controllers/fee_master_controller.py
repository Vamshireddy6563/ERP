from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.schemas.fee_master_schema import FeeMasterCreate, FeeMasterUpdate
from app.models.fee_master_model import FeeMaster
from sqlalchemy.exc import SQLAlchemyError
from app.models.fee_main_master_model import FeeMainMaster
from app.models.society_model import SocietyMaster


def get_fee_master(db: Session, skip: int = 0, limit: int = 100):
    try:
        return db.query(FeeMaster).offset(skip).limit(limit).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching fee masters: {str(e)}"
        )


def get_fee_master_by_id(db: Session, fee_id: int):
    try:
        fee = db.query(FeeMaster).filter(FeeMaster.fee_master_id == fee_id).first()
        if not fee:
            raise HTTPException(status_code=404, detail="Fee Master not found")
        return fee
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching fee master: {str(e)}"
        )


def create_fee_master(db: Session, fee: FeeMasterCreate):
    try:
        new_fee = FeeMaster(**fee.dict())
        db.add(new_fee)
        db.commit()
        db.refresh(new_fee)
        return new_fee
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating fee master: {str(e)}"
        )


def update_fee_master(db: Session, fee_id: int, fee: FeeMasterUpdate):
    try:
        db_fee = db.query(FeeMaster).filter(FeeMaster.fee_master_id == fee_id).first()
        if not db_fee:
            raise HTTPException(status_code=404, detail="Fee Master not found")

        for key, value in fee.dict().items():
            setattr(db_fee, key, value)
        db.commit()
        db.refresh(db_fee)
        return db_fee
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating fee master: {str(e)}"
        )


def delete_fee_master(db: Session, fee_id: int):
    try:
        db_fee = db.query(FeeMaster).filter(FeeMaster.fee_master_id == fee_id).first()
        if not db_fee:
            raise HTTPException(status_code=404, detail="Fee Master not found")

        db.delete(db_fee)
        db.commit()
        return True
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting fee master: {str(e)}"
        )



def get_fee_master_details(db: Session):
    try:
        result = (
            db.query(
                FeeMaster.fee_name,
                FeeMainMaster.main_fee_name,
                SocietyMaster.society_name
            )
            .join(FeeMainMaster, FeeMaster.fee_main_master_id == FeeMainMaster.fee_main_master_id)
            .join(SocietyMaster, FeeMaster.feesociety_id == SocietyMaster.id)
            .all()
        )
        return result
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching fee master details: {str(e)}"
        )
