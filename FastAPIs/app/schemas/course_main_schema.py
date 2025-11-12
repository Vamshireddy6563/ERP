from pydantic import BaseModel, field_validator
from typing import Optional
from enum import Enum

class DurationType(str, Enum):
    Months = "Months"
    Years = "Years"
    Weeks = "Weeks"

class CourseMode(str, Enum):
    Online = "Online"
    Offline = "Offline"
    Hybrid = "Hybrid"

class CourseMainBase(BaseModel):
    course_main_name: str
    course_main_code: str
    full_course_name: str
    course_duration: int
    duration_type: DurationType
    course_mode: Optional[CourseMode] = CourseMode.Offline
    course_type: Optional[int] = 0
    fee_applied: Optional[float] = 0.00
    inst_id: Optional[int] = None
    course_code: str


    @field_validator("duration_type", mode="before")
    def normalize_duration_type(cls, v):
        if isinstance(v, str):
            return v.capitalize()
        return v

    @field_validator("course_mode", mode="before")
    def normalize_course_mode(cls, v):
        if isinstance(v, str):
            return v.capitalize()
        return v

class CourseMainCreate(CourseMainBase):
    pass

class CourseMainUpdate(CourseMainBase):
    pass

class CourseMainOut(CourseMainBase):
    main_course_id: int

    class Config:
        from_attributes = True
