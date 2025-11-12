from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey
from app.database import Base 


class VehicleStops(Base):
    __tablename__ = "vehicle_stops"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    route_id = Column(Integer, ForeignKey("vehicle_route.id"), nullable=False)
    from_stop = Column(String(50), nullable=False)
    to_stop = Column(String(50), nullable=False)
    fee = Column(DECIMAL(10,2), nullable=False)
    year_id = Column(Integer, ForeignKey("yearmaster.year_id"), nullable=False)
