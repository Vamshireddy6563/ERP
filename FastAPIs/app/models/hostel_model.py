from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from sqlalchemy.sql import func
from app.models.society_model import SocietyMaster


class HostelMaster(Base):
    __tablename__ = "HostelMaster"

    hostel_id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    hostel_name = Column(String(100), nullable=False)
    hostel_shortcode = Column(String(100), nullable=False)
    hostel_city = Column(String(100), nullable=False)
    hostel_address = Column(String(100), nullable=False)
    society_id = Column(Integer, ForeignKey("SocietyMaster.id"), nullable=True)


    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

