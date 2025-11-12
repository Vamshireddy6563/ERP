from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime

class HostelCreate(BaseModel):
    hostel_name: str
    hostel_shortcode: str
    hostel_city: str
    hostel_address: str
    society_id: Optional[int] = None  

class HostelOut(BaseModel):
    hostel_id: int
    hostel_name: str
    hostel_shortcode: str
    hostel_city: str
    hostel_address: str
    society_id: Optional[int] = None
    
    
    model_config = ConfigDict(from_attributes=True)
