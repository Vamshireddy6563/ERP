from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from app.models.vehicle_master_model import VehicleMaster
from app.schemas.vehicle_master_schema import VehicleMasterCreate, VehicleMasterUpdate


def get_all_vehicles(db: Session):
    try:
        return db.query(VehicleMaster).all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def get_vehicle_by_id(db: Session, vehicle_id: int):
    try:
        vehicle = db.query(VehicleMaster).filter(VehicleMaster.id == vehicle_id).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
        return vehicle
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def create_vehicle(db: Session, vehicle_data: VehicleMasterCreate):
    try:
        new_vehicle = VehicleMaster(**vehicle_data.dict())
        db.add(new_vehicle)
        db.commit()
        db.refresh(new_vehicle)
        return new_vehicle
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def update_vehicle(db: Session, vehicle_id: int, update_data: VehicleMasterUpdate):
    try:
        vehicle = db.query(VehicleMaster).filter(VehicleMaster.id == vehicle_id).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")

        for key, value in update_data.dict().items():
            setattr(vehicle, key, value)

        db.commit()
        db.refresh(vehicle)
        return vehicle
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def delete_vehicle(db: Session, vehicle_id: int):
    try:
        vehicle = db.query(VehicleMaster).filter(VehicleMaster.id == vehicle_id).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
        db.delete(vehicle)
        db.commit()
        return {"message": "Vehicle deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
