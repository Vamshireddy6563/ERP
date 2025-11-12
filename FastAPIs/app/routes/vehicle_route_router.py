from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.vehicle_route_schema import VehicleRouteCreate, VehicleRouteUpdate, VehicleRouteOut
from app.controllers.vehicle_route_controller import (
    createRoute,
    get_routes,
    get_route_by_id,
    update_vehicle_route,
    delete_route
)

router = APIRouter(
    prefix="/vehicle-routes",
    tags=["Vehicle Routes"],
)

@router.post("/", response_model=VehicleRouteOut)
def create_vehicle_route(vehicle_route: VehicleRouteCreate, db: Session = Depends(get_db)):
    db_route = createRoute(db, vehicle_route)
    if not db_route:
        raise HTTPException(status_code=400, detail="Failed to create vehicle route")
    return db_route


@router.get("/", response_model=List[VehicleRouteOut])
def read_vehicle_routes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    routes = get_routes(db, skip=skip, limit=limit)
    if not routes:
        raise HTTPException(status_code=404, detail="No vehicle routes found")
    return routes


@router.get("/{route_id}", response_model=VehicleRouteOut)
def read_vehicle_route_by_id(route_id: int, db: Session = Depends(get_db)):
    db_route = get_route_by_id(db, route_id)
    if not db_route:
        raise HTTPException(status_code=404, detail="Vehicle route not found")
    return db_route


@router.put("/{route_id}", response_model=VehicleRouteOut)
def update_vehicle_route_by_id(route_id: int, vehicle_route: VehicleRouteUpdate, db: Session = Depends(get_db)):
    db_route = update_vehicle_route(db, route_id, vehicle_route)
    if not db_route:
        raise HTTPException(status_code=404, detail="Vehicle route not found or update failed")
    return db_route


@router.delete("/{route_id}", response_model=dict)
def delete_vehicle_route(route_id: int, db: Session = Depends(get_db)):
    result = delete_route(db, route_id)
    if not result:
        raise HTTPException(status_code=404, detail="Vehicle route not found or could not be deleted")
    return {"message": "Vehicle route deleted successfully"}
