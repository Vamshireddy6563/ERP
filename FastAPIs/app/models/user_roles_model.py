from sqlalchemy import Column, Integer, String
from app.database import Base

class UserRoleMaster(Base):
    __tablename__ = "UserRoleMaster"

    id = Column(Integer, primary_key=True, index=True)
    permission_type = Column(
        String(50),
        default="Student",
        nullable=False
    )
