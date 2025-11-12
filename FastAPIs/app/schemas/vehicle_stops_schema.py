from pydantic import BaseModel
from decimal import Decimal

class VehicleStopsBase(BaseModel):
    route_id: int
    from_stop: str
    to_stop: str
    fee: Decimal
    year_id: int

class VehicleStopsCreate(VehicleStopsBase):
    pass

class VehicleStopsUpdate(VehicleStopsBase):
    pass

class VehicleStopsResponse(VehicleStopsBase):
    id: int

    class Config:
        from_attributes = True
