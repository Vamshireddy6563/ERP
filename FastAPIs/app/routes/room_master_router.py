from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.room_master_schema import RoomMasterResponse, RoomMasterCreate
from app.controllers import room_master_controller

router = APIRouter(
    prefix="/room_master",
    tags=["Room Master"]
)

@router.get("/", response_model=List[RoomMasterResponse])
def get_rooms(db: Session = Depends(get_db)):
    return room_master_controller.get_all_rooms(db)

@router.post("/", response_model=RoomMasterResponse)
def create_room(room: RoomMasterCreate, db: Session = Depends(get_db)):
    return room_master_controller.create_room(db, room)

@router.get("/{room_id}", response_model=RoomMasterResponse)
def get_room(room_id: int, db: Session = Depends(get_db)):
    db_room = room_master_controller.get_room_by_id(db, room_id)
    if not db_room:
        raise HTTPException(status_code=404, detail="Room not found")
    return db_room

@router.put("/{room_id}", response_model=RoomMasterResponse)
def update_room(room_id: int, room: RoomMasterCreate, db: Session = Depends(get_db)):
    updated_room = room_master_controller.update_room(db, room_id, room)
    if not updated_room:
        raise HTTPException(status_code=404, detail="Room not found")
    return updated_room

@router.delete("/{room_id}")
def delete_room(room_id: int, db: Session = Depends(get_db)):
    deleted = room_master_controller.delete_room(db, room_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Room not found")
    return {"detail": "Room deleted successfully"}
