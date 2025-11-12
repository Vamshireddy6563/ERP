from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class VehicleMaster(Base):
    __tablename__ = "vehicle_master"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, nullable=False)
    vehicle_no = Column(String(20), unique=True, nullable=False)
    device_imei = Column(String(20), unique=True, nullable=False)
    inst_id = Column(Integer, ForeignKey("InstituteMaster.id"), nullable=False)
    vehicle_regno = Column(String(20), unique=True, nullable=False)
    busno = Column(String(20), unique=True, nullable=False)
    busroute = Column(String(20), unique=True, nullable=False)
    embedtag = Column(String(20), unique=True, nullable=False)
