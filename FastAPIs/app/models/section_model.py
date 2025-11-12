from sqlalchemy import Column, Integer, String
from app.database import Base

class SectionMaster(Base):
    __tablename__ = "sectionmaster"

    section_id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    section_name = Column(String(100), nullable=False)
    academic_course_id = Column(Integer, nullable=False)
    comp_course_id = Column(Integer, nullable=False)
    campus_id = Column(Integer, nullable=True)
    inst_id = Column(Integer, nullable=True)
