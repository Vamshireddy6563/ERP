from sqlalchemy import Column, Integer, String, Enum, DECIMAL, SmallInteger
from app.database import Base
import enum

class DurationType(str, enum.Enum):
    Months = "Months"
    Years = "Years"
    Weeks = "Weeks"

class CourseMode(str, enum.Enum):
    Online = "Online"
    Offline = "Offline"
    Hybrid = "Hybrid"

class CourseMain(Base):
    __tablename__ = "course_main_master"

    main_course_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    course_main_name = Column(String(150), nullable=False)
    course_main_code = Column(String(50), nullable=False)
    full_course_name = Column(String(255), nullable=False)
    course_duration = Column(Integer, nullable=False)
    duration_type = Column(Enum(DurationType), nullable=False)
    course_mode = Column(Enum(CourseMode), default=CourseMode.Offline)
    course_type = Column(SmallInteger, default=0)
    fee_applied = Column(DECIMAL(10, 2), default=0.00)
    inst_id = Column(Integer, nullable=True)
    course_code = Column(String(50), nullable=False)
