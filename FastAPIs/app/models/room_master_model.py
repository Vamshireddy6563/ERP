from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base

class RoomMaster(Base):
    __tablename__ = "room_master"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    room_name = Column(String(100), nullable=False)
    room_no = Column(String(20), nullable=False, unique=True)
    floor_id = Column(Integer, ForeignKey("floormaster.id"), nullable=False)
    hostel_id = Column(Integer, ForeignKey("HostelMaster.hostel_id"), nullable=False)
    campus_id = Column(Integer, ForeignKey("CampusMaster.campus_id"), nullable=False)
    student_code = Column(String(50), nullable=True)
    student_info = Column(Text, nullable=True)
