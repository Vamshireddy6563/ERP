from sqlalchemy import Column, Integer, String, Enum, ForeignKey,JSON
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.campus_model import CampusMaster
from app.models.institute_model import InstituteMaster
from app.models.user_roles_model import UserRoleMaster  

class UserMaster(Base):
    __tablename__ = "UserMaster"

    user_id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    user_name = Column(String(100), nullable=False)
    user_email = Column(String(50), nullable=False, unique=True)
    user_mobile = Column(String(15), nullable=False, unique=True)
    permission_id = Column(Integer, ForeignKey("UserRoleMaster.id"), index=True)  
    alloted_campus_ids = Column(String(50), nullable=True)   
    alloted_inst_ids = Column(String(50), nullable=True) 
    campus_id = Column(Integer, ForeignKey("CampusMaster.campus_id"), index=True)
    inst_id = Column(Integer, ForeignKey("InstituteMaster.id"), index=True)
    user_status = Column(Enum("Active", "Inactive", name="user_status"), default="Active")
