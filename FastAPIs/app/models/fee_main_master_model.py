from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base
from sqlalchemy.orm import relationship


class FeeMainMaster(Base):
    __tablename__ = "fee_main_master"

    fee_main_master_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    main_fee_name = Column(String(100), nullable=False)
    fee_code = Column(String(50), nullable=False)
    one_time_fee = Column(Boolean, default=False)
    partial_fee_allowed = Column(Boolean, default=False)
    transferable = Column(Boolean, default=False)

