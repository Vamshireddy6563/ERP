from sqlalchemy import Column, Integer, String, Boolean, DECIMAL, ForeignKey, Float
from app.database import Base
from sqlalchemy.orm import relationship
from app.models.society_model import SocietyMaster
from app.models.fee_main_master_model import FeeMainMaster

class FeeMaster(Base):
    __tablename__ = "fee_master"

    fee_master_id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    fee_main_master_id = Column(Integer, ForeignKey("fee_main_master.fee_main_master_id"), nullable=True)
    fee_name = Column(String(100), nullable=False)
    fee_shortcode = Column(String(100), nullable=False, unique=True)
    concession = Column(Boolean, default=False)
    fine_applied = Column(Boolean, default=False)
    refundable = Column(Boolean, default=False)
    is_material = Column(Boolean, default=False)
    feesociety_id = Column(Integer, ForeignKey("SocietyMaster.id"), nullable=True)  
    feegst = Column(Float, default=0.00)
    feegstcat = Column(String(50), nullable=True)

    main_fee = relationship("FeeMainMaster", backref="child_fees")
    society = relationship("SocietyMaster", backref="fees") 
