from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from app.models.room_master_model import RoomMaster
from app.schemas.room_master_schema import RoomMasterCreate


def get_all_rooms(db: Session):
    try:
        return db.query(RoomMaster).all()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def create_room(db: Session, room_data: RoomMasterCreate):
    try:
        new_room = RoomMaster(**room_data.dict())
        db.add(new_room)
        db.commit()
        db.refresh(new_room)
        return new_room
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")


def get_room_by_id(db: Session, room_id: int):
    try:
        room = db.query(RoomMaster).filter(RoomMaster.id == room_id).first()
        if not room:
            raise HTTPException(status_code=404, detail="Room not found")
        return room
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

def update_room(db: Session, room_id: int, room_data: RoomMasterCreate):
    try:
        room = db.query(RoomMaster).filter(RoomMaster.id == room_id).first()
        if not room:
            raise HTTPException(status_code=404, detail="Room not found")
        
        for key, value in room_data.dict().items():
            setattr(room, key, value)
        
        db.commit()
        db.refresh(room)
        return room
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

def delete_room(db: Session, room_id: int):
    try:
        room = db.query(RoomMaster).filter(RoomMaster.id == room_id).first()
        if not room:
            raise HTTPException(status_code=404, detail="Room not found")
        db.delete(room)
        db.commit()
        return {"message": "Room deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")
