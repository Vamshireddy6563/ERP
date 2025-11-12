from pydantic import BaseModel

class FloorMasterBase(BaseModel):
    floorname: str
    floorcode: str
    hostel_id: int
    campus_id: int   

class FloorMasterCreate(FloorMasterBase):
    pass

class FloorMasterUpdate(FloorMasterBase):
    pass

class FloorMasterOut(FloorMasterBase):
    id: int

    class Config:
        from_attributes = True