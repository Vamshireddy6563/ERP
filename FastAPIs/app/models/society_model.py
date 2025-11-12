from sqlalchemy import Column, Integer, String
from app.database import Base

class SocietyMaster(Base):
    __tablename__ = "SocietyMaster"
    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    society_name = Column(String(100), nullable=False)
    address = Column(String(255))
    soc_short_code = Column(String(20))
    gstin = Column(String(30))
    societylabel = Column(String(50))
