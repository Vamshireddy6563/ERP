from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base
from app.models.campus_model import CampusMaster

class VehicleRoute(Base):
    __tablename__ = "vehicle_route"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    campus_id = Column(Integer, ForeignKey("CampusMaster.campus_id"), nullable=False)
    route_name = Column(String(100), nullable=False)
    route_short_code = Column(String(20), nullable=False)