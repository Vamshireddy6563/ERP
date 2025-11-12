from pydantic import BaseModel
from typing import Optional

class RoomMasterBase(BaseModel):
    room_name: str
    room_no: str
    floor_id: int
    hostel_id: int
    campus_id: int
    student_code: Optional[str] = None
    student_info: Optional[str] = None

class RoomMasterCreate(RoomMasterBase):
    pass

class RoomMasterResponse(RoomMasterBase):
    id: int
    class Config:
        from_attributes = True
