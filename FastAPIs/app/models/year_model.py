from sqlalchemy import Column, Integer, String, Date, TIMESTAMP, func, SmallInteger
from app.database import Base

class YearMaster(Base):
    __tablename__ = "yearmaster"

    year_id = Column(Integer, primary_key=True, index=True)
    year_type = Column(SmallInteger, nullable=False, default=0)
    year_name = Column(String(20), nullable=False)
    year_start = Column(Date, nullable=False)
    year_end = Column(Date, nullable=False)
    student_year = Column(String(10), nullable=True)
    current_year = Column(SmallInteger, nullable=False, default=0)
    year_code = Column(String(5), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
