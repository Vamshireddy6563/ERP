from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey
from app.database import Base

class FeeStructure(Base):
    __tablename__ = "fee_structure"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    fee_main_master_id = Column(Integer, ForeignKey("fee_main_master.fee_main_master_id"), nullable=False)
    fee_master_id = Column(Integer, ForeignKey("fee_master.fee_master_id"), nullable=False)
    course_id = Column(Integer, nullable=False)
    campus_id = Column(Integer, nullable=False)
    adm_cat_id = Column(Integer, nullable=True)
    currency_id = Column(Integer, nullable=True)
    academic_year_id = Column(Integer, nullable=False)
    terms = Column(String(50), nullable=False)
    amount = Column(DECIMAL(10, 2), default=0.00)
    max_conc = Column(DECIMAL(10, 2), default=0.00)
    inst_id = Column(Integer, nullable=True)
    fsociety_id = Column(Integer, nullable=True)
    feetax = Column(DECIMAL(5, 2), default=0.00)
