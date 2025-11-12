from pydantic import BaseModel, Field

class VehicleMasterBase(BaseModel):
    vehicle_no: str = Field(..., max_length=20)
    device_imei: str = Field(..., max_length=20)
    inst_id: int
    vehicle_regno: str = Field(..., max_length=20)
    busno: str = Field(..., max_length=20)
    busroute: str = Field(..., max_length=20)
    embedtag: str = Field(..., max_length=20)


class VehicleMasterCreate(VehicleMasterBase):
    pass


class VehicleMasterUpdate(VehicleMasterBase):
    pass


class VehicleMasterResponse(VehicleMasterBase):
    id: int

    class Config:
        from_attributes = True
