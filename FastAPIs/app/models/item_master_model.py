from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from app.database import Base

class ItemMaster(Base):
    __tablename__ = "item_master"

    item_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    item_name = Column(String(100), nullable=False)
    item_code = Column(String(100), nullable=False, unique=True)
    item_group_id = Column(Integer, ForeignKey("item_group.item_group_id"), nullable=False)
    internal_use = Column(Boolean, nullable=False, default=False)
    active = Column(Boolean, nullable=False, default=True)
