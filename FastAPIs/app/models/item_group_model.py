from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class ItemGroup(Base):
    __tablename__ = "item_group"

    item_group_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    item_group_name = Column(String(100), unique=True, nullable=False)
    item_society_id = Column(Integer, ForeignKey("SocietyMaster.id"), nullable=False)
