from sqlalchemy import Column, Integer, String, Enum, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class CourseMaster(Base):
    __tablename__ = "coursemaster"

    course_id = Column(Integer, primary_key=True, index=True)
    main_course_id = Column(Integer, ForeignKey("course_main_master.main_course_id"), nullable=True)
    course_name = Column(String(150), nullable=False)
    course_order = Column(Integer, default=0)

    inst_id = Column(Integer, ForeignKey("InstituteMaster.id"), nullable=True)

    course_type = Column(Boolean, default=False)
    fee_applied = Column(Boolean, default=False)
    duration_type = Column(Enum('Months', 'Years', 'Weeks', 'Days'), nullable=False)
    course_fullname = Column(String(255), nullable=True)

    main_course = relationship("CourseMain", backref="courses")
    institute = relationship("InstituteMaster", backref="courses")