from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class CampusMaster(Base):
    __tablename__ = "CampusMaster"

    campus_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    campus_name = Column(String(255), nullable=False)
    campus_shortcode = Column(String(100), nullable=False)
    campus_incharge = Column(String(100))
    campus_address = Column(String(200))
    campus_city = Column(String(100))
    remarks = Column(String(100))
    campus_email = Column(String(100), nullable=False)
    campus_phone = Column(String(15))

    inst_id = Column(Integer, ForeignKey("InstituteMaster.id"), index=True, nullable=False)
    society_id = Column(Integer, ForeignKey("SocietyMaster.id"), index=True, nullable=False)  

    institute = relationship("InstituteMaster", backref="campuses")
    society = relationship("SocietyMaster", backref="campuses")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
