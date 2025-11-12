from sqlalchemy import Column, Integer, String
from app.database import Base

class InstituteMaster(Base):
    __tablename__ = "InstituteMaster"

    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    institute_name = Column(String(100), nullable=False)
    short_code = Column(String(20))
