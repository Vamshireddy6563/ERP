from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.vehicle_master_schema import VehicleMasterCreate, VehicleMasterUpdate, VehicleMasterResponse
from app.controllers import vehicle_master_controller as controller

router = APIRouter(prefix="/vehicles", tags=["Vehicle Master"])


@router.get("/", response_model=list[VehicleMasterResponse])
def get_all_vehicles(db: Session = Depends(get_db)):
    vehicle = controller.get_all_vehicles(db)
    if not vehicle:
        raise HTTPException(status_code=404, detail="No vehicles found")
    return vehicle

@router.get("/{vehicle_id}", response_model=VehicleMasterResponse)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = controller.get_vehicle_by_id(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

@router.post("/", response_model=VehicleMasterResponse)
def create_vehicle(vehicle_data: VehicleMasterCreate, db: Session = Depends(get_db)):
    vehicle = controller.create_vehicle(db, vehicle_data)
    if not vehicle:
        raise HTTPException(status_code=400, detail="Vehicle creation failed")
    return vehicle


@router.put("/{vehicle_id}", response_model=VehicleMasterResponse)
def update_vehicle(vehicle_id: int, update_data: VehicleMasterUpdate, db: Session = Depends(get_db)):
    vehicle = controller.update_vehicle(db, vehicle_id, update_data)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle


@router.delete("/{vehicle_id}")
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = controller.delete_vehicle(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return {"detail": "Vehicle deleted successfully"}
