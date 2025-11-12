from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime
from app.schemas.hostel_schema import HostelOut

class CampusCreate(BaseModel):
    campus_name: str
    campus_shortcode: str
    campus_incharge: Optional[str] = None
    campus_address: Optional[str] = None
    campus_city: Optional[str] = None
    remarks: Optional[str] = None
    campus_email: str
    campus_phone: Optional[str] = None
    inst_id: int
    society_id: int

class CampusOut(CampusCreate):
    campus_id: int
    campus_name: str
    campus_shortcode: str
    campus_incharge: Optional[str] = None
    campus_address: Optional[str] = None
    campus_city: Optional[str] = None
    remarks: Optional[str] = None
    campus_email: str
    campus_phone: Optional[str] = None
    inst_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class CampusDetailOut(BaseModel):
    society_id: int                 
    society_name: str
    society_address: Optional[str]
    institute_name: str
    campus_name: str
    campus_incharge: Optional[str]
    campus_city: Optional[str]
    campus_address: Optional[str]
    campus_phone: Optional[str]

    model_config = ConfigDict(from_attributes=True)

