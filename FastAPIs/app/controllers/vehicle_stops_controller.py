from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from app.models.vehicle_stops_model import VehicleStops
from app.schemas.vehicle_stops_schema import VehicleStopsCreate, VehicleStopsUpdate

def get_vehicle_stops(db: Session, vehicle_stops_id: int):
    try:
        return db.query(VehicleStops).filter(VehicleStops.id == vehicle_stops_id).first()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def get_all_vehicle_stops(db: Session, skip: int = 0, limit: int = 100):
    try:
        return db.query(VehicleStops).offset(skip).limit(limit).all()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def create_vehicle_stops(db: Session, vehicle_stops: VehicleStopsCreate):
    try:
        db_vehicle_stops = VehicleStops(**vehicle_stops.dict())
        db.add(db_vehicle_stops)
        db.commit()
        db.refresh(db_vehicle_stops)
        return db_vehicle_stops
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def update_vehicle_stops(db: Session, vehicle_stops_id: int, vehicle_stops: VehicleStopsUpdate):
    try:
        db_vehicle_stops = db.query(VehicleStops).filter(VehicleStops.id == vehicle_stops_id).first()
        if db_vehicle_stops:
            for key, value in vehicle_stops.dict().items():
                setattr(db_vehicle_stops, key, value)
            db.commit()
            db.refresh(db_vehicle_stops)
        return db_vehicle_stops
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def delete_vehicle_stops(db: Session, vehicle_stops_id: int):
    try:
        db_vehicle_stops = db.query(VehicleStops).filter(VehicleStops.id == vehicle_stops_id).first()
        if db_vehicle_stops:
            db.delete(db_vehicle_stops)
            db.commit()
        return db_vehicle_stops
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
