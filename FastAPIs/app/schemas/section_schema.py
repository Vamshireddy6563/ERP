from pydantic import BaseModel
from typing import Optional

class SectionBase(BaseModel):
    section_name: str
    academic_course_id: int
    comp_course_id: int
    campus_id: Optional[int] = None
    inst_id: Optional[int] = None

class SectionCreate(SectionBase):
    pass

class SectionUpdate(SectionBase):
    pass

class SectionOut(SectionBase):
    section_id: int

    class Config:
        from_attributes = True