from sqlalchemy import Column, Integer
from app.database import Base

class AcademicToCompMap(Base):
    __tablename__ = "academictocompmap"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    academic_id = Column(Integer, nullable=False)
    compt_id = Column(Integer, nullable=False)