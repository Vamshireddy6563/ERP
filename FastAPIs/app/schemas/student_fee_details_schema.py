from pydantic import BaseModel
from typing import Optional
from datetime import date

class StudentFeeDetailsBase(BaseModel):
    student_id: int
    fee_main_master_id: int
    fee_id: int
    inst_id: int
    school_id: int
    campus_id: int
    course_id: int
    course_fee: float
    fee_conc: Optional[float] = 0.00
    student_fee: float
    term_number: int
    term_amount: float
    term_duedate: Optional[date]
    term_due_amount: Optional[float] = 0.00
    fine: Optional[float] = 0.00
    year_id: int
    currency_id: int
    max_term: Optional[int] = 3
    student_status: Optional[str] = "Active"
    society_id: Optional[int]
    gstpercent: Optional[float] = 0.00
    gsttype: Optional[str] = None

class StudentFeeDetailsCreate(StudentFeeDetailsBase):
    pass

class StudentFeeDetailsResponse(StudentFeeDetailsBase):
    student_fee_id: int

    class Config:
        from_attributes = True
