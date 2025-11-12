from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class FloorMaster(Base):
    __tablename__ = "floormaster"

    id = Column(Integer, primary_key=True, autoincrement=True)
    floorname = Column(String(50), nullable=False)
    floorcode = Column(String(50), nullable=False, unique=True)
    hostel_id = Column(Integer, ForeignKey("HostelMaster.hostel_id"), nullable=False)
    campus_id = Column(Integer, ForeignKey("CampusMaster.campus_id"), nullable=False)
