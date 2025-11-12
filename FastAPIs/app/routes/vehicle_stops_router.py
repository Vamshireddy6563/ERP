from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.controllers.vehicle_stops_controller import (
    create_vehicle_stops,
    get_vehicle_stops,
    get_all_vehicle_stops,
    update_vehicle_stops,
    delete_vehicle_stops
)
from app.schemas.vehicle_stops_schema import VehicleStopsCreate, VehicleStopsUpdate, VehicleStopsResponse
from app.database import get_db

router = APIRouter(prefix="/vehicle_stops", tags=["Vehicle Stops"])

@router.post("/", response_model=VehicleStopsResponse)
def create_vehicle_stops_route(vehicle_stops: VehicleStopsCreate, db: Session = Depends(get_db)):
    return create_vehicle_stops(db, vehicle_stops)

@router.get("/", response_model=List[VehicleStopsResponse])
def read_vehicle_stops(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_all_vehicle_stops(db, skip, limit)

@router.get("/{vehicle_stops_id}", response_model=VehicleStopsResponse)
def read_vehicle_stops_by_id(vehicle_stops_id: int, db: Session = Depends(get_db)):
    db_vehicle_stops = get_vehicle_stops(db, vehicle_stops_id)
    if not db_vehicle_stops:
        raise HTTPException(status_code=404, detail="Vehicle stop not found")
    return db_vehicle_stops

@router.put("/{vehicle_stops_id}", response_model=VehicleStopsResponse)
def update_vehicle_stops_route(vehicle_stops_id: int, vehicle_stops: VehicleStopsUpdate, db: Session = Depends(get_db)):
    db_vehicle_stops = update_vehicle_stops(db, vehicle_stops_id, vehicle_stops)
    if not db_vehicle_stops:
        raise HTTPException(status_code=404, detail="Vehicle stop not found")
    return db_vehicle_stops

@router.delete("/{vehicle_stops_id}", response_model=dict)
def delete_vehicle_stops_route(vehicle_stops_id: int, db: Session = Depends(get_db)):
    db_vehicle_stops = delete_vehicle_stops(db, vehicle_stops_id)
    if not db_vehicle_stops:
        raise HTTPException(status_code=404, detail="Vehicle stop not found")
    return {"detail": "Vehicle stop deleted successfully"}
