from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime

class SubjectBase(BaseModel):
    subject_name: str
    sub_shortcode: str
    subjectlabel: str
    inst_id: int
    cocurricular:bool

class SubjectCreate(SubjectBase):
    pass

class SubjectUpdate(BaseModel):
    subject_name: str
    sub_shortcode: str
    subjectlabel: str
    inst_id: int
    cocurricular:bool
    
class SubjectOut(SubjectBase):
    id: int
    subject_name: str
    sub_shortcode: str
    subjectlabel: str
    inst_id: int
    cocurricular:bool

    model_config = ConfigDict(from_attributes=True)
