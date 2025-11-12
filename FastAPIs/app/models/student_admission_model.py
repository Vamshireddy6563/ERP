from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.dialects.mysql import TINYINT
from app.database import Base


class StudentAdmission(Base):
    __tablename__ = "student_admission"

    master_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    year_id = Column(Integer, ForeignKey("yearmaster.year_id"))
    academic_course_id = Column(Integer, ForeignKey("coursemaster.course_id"))
    competancy_course_id = Column(Integer)
    course_type = Column(TINYINT, default=0)
    campus_id = Column(Integer, ForeignKey("CampusMaster.campus_id"))
    inst_id = Column(Integer, ForeignKey("InstituteMaster.id"))
    school_id = Column(String(25), unique=True, nullable=False)
    sec_id = Column(Integer, ForeignKey("sectionmaster.section_id"))
    roll_no = Column(String(25), nullable=False)
    hostel = Column(Boolean, default=False)
    bus = Column(Boolean, default=False)
    medium = Column(String(25), nullable=False)
    created = Column(DateTime, server_default=func.now())
    updated = Column(DateTime, onupdate=func.now())
    user_name = Column(String(50), nullable=False)
    student_id = Column(Integer, ForeignKey("student_personal_info.student_id"))
    vehicle_route_id = Column(Integer,ForeignKey("vehicle_route.id"), nullable=False)
    vehicle_stop_id = Column(Integer,ForeignKey("vehicle_stops.id"), nullable=False)
    vehicle_id = Column(Integer,ForeignKey("vehicle_master.id"), nullable=False)
    floor_id = Column(Integer,ForeignKey("floormaster.id"), nullable=False)
    room_id = Column(Integer,ForeignKey("room_master.id"), nullable=False)
    student_status = Column(String(25), nullable=False)
    smc_order = Column(TINYINT)
