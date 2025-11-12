from pydantic import BaseModel

class VehicleRouteBase(BaseModel):
    campus_id: int
    route_name: str
    route_short_code: str

class VehicleRouteCreate(VehicleRouteBase):
    pass

class VehicleRouteUpdate(VehicleRouteBase):
    pass
class VehicleRouteOut(VehicleRouteBase):
    id: int


    class Config:
        from_attributes = True