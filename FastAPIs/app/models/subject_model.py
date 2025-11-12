from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from app.database import Base
from sqlalchemy.sql import func
from app.models.institute_model import InstituteMaster


class SubjectMaster(Base):
    __tablename__ = "subjectmaster"

    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    subject_name = Column(String(255), nullable=False)
    sub_shortcode = Column(String(100), nullable=False)
    subjectlabel = Column(String(50), nullable=True)
    inst_id = Column(Integer, ForeignKey("InstituteMaster.id"), index=True)
    cocurricular = Column(Boolean, default=True)

