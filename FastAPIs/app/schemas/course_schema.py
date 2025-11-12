from pydantic import BaseModel
from typing import Optional
from enum import Enum as PyEnum


class DurationType(str, PyEnum):
    Months = "Months"
    Years = "Years"
    Weeks = "Weeks"
    Days = "Days"


# --------------------- Base Schemas ---------------------

class CourseBase(BaseModel):
    main_course_id: Optional[int]
    course_name: str
    course_order: Optional[int] = 0
    inst_id: Optional[int]
    course_type: Optional[bool] = False
    fee_applied: Optional[bool] = False
    duration_type: DurationType
    course_fullname: Optional[str]


class CourseCreate(CourseBase):
    pass


class CourseResponse(CourseBase):
    course_id: int

    class Config:
        orm_mode = True  # Corrected


from pydantic import BaseModel

class CourseWithDetails(BaseModel):
    institute_name: str
    course_main_name: str
    course_duration: int
    duration_type: str
    course_mode: str
    main_course_type: int
    course_name: str
    course_order: int
    fee_applied: bool

    class Config:
        from_attributes = True