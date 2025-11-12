from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class StudentAdmissionBase(BaseModel):
    year_id: int
    academic_course_id: int
    competancy_course_id: int
    course_type: Optional[int] = 0
    campus_id: int
    inst_id: int
    school_id: str
    sec_id: int
    roll_no: str
    hostel: Optional[bool] = False
    bus: Optional[bool] = False
    medium: str
    user_name: str
    student_id: int
    vehicle_route_id: int
    vehicle_stop_id: int
    vehicle_id: int
    floor_id: int
    room_id: int
    student_status: str
    smc_order: Optional[int] = 0

class StudentAdmissionCreate(StudentAdmissionBase):
    pass

class StudentAdmissionUpdate(StudentAdmissionBase):
    pass

class StudentAdmissionResponse(StudentAdmissionBase):
    master_id: int
    created: datetime
    updated: Optional[datetime]

    class Config:
        from_attributes = True
