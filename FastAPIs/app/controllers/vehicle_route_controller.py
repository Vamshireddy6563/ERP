from sqlalchemy.orm import Session
from fastapi import  HTTPException,status
from sqlalchemy.exc import SQLAlchemyError
from app.models.vehicle_route_model import VehicleRoute
from app.schemas.vehicle_route_schema import VehicleRouteCreate, VehicleRouteUpdate


def createRoute(db: Session, vehicle_route: VehicleRouteCreate):
    try:
        db_route = VehicleRoute(**vehicle_route.dict())
        db.add(db_route)
        db.commit()
        db.refresh(db_route)
        return db_route
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def get_routes(db: Session, skip: int = 0, limit: int = 100):
    try:
        return db.query(VehicleRoute).offset(skip).limit(limit).all()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def get_route_by_id(db: Session, route_id: int):
    try:
        return db.query(VehicleRoute).filter(VehicleRoute.id == route_id).first()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def update_vehicle_route(db: Session, route_id: int, vehicle_route: VehicleRouteUpdate):
    try:
        db_route = db.query(VehicleRoute).filter(VehicleRoute.id == route_id).first()
        if not db_route:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Route not found")

        for key, value in vehicle_route.dict().items():
            setattr(db_route, key, value)
        
        db.commit()
        db.refresh(db_route)
        return db_route
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

def delete_route(db: Session, route_id: int):
    try:
        db_route = db.query(VehicleRoute).filter(VehicleRoute.id == route_id).first()
        if not db_route:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Route not found")
        
        db.delete(db_route)
        db.commit()
        return {"detail": "Route deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))