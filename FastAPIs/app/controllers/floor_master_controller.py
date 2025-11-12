from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from app.models.floor_master_model import FloorMaster
from app.schemas.floor_master_schema import FloorMasterCreate, FloorMasterUpdate


def get_all(db: Session):
    return db.query(FloorMaster).all()


def get_by_id(db: Session, id: int):
    return db.query(FloorMaster).filter(FloorMaster.id == id).first()


def create(db: Session, obj_in: FloorMasterCreate):
    db_obj = FloorMaster(**obj_in.dict())
    db.add(db_obj)
    try:
        db.commit()
        db.refresh(db_obj)
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")
    return db_obj


def update(db: Session, id: int, obj_in: FloorMasterUpdate):
    db_obj = db.query(FloorMaster).filter(FloorMaster.id == id).first()
    if not db_obj:
        return None

    for key, value in obj_in.dict(exclude_unset=True).items():
        setattr(db_obj, key, value)

    try:
        db.commit()
        db.refresh(db_obj)
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")
    return db_obj


def delete(db: Session, id: int):
    db_obj = db.query(FloorMaster).filter(FloorMaster.id == id).first()
    if not db_obj:
        return None

    try:
        db.delete(db_obj)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")

    return db_obj
