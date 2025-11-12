from pydantic import BaseModel
from datetime import date

class StudentBase(BaseModel):
    first_name: str
    surname: str
    father_name: str
    mother_name: str
    gender: str
    mobile_no: str
    street: str
    city: str
    district: str
    state: str
    zip: str
    father_occupation: str
    father_annual_income: float
    nationality: str = "india"
    religion: str
    email: str
    mole1: str
    mole2: str
    caste: str
    sub_caste: str
    student_no: int
    admission_no: str
    student_status: str
    dob: date
    previous_course: str
    previous_school: str
    previous_city: str
    previous_marks: float
    land_number: str
    aadhar_no: str

class StudentCreate(StudentBase):
    pass

class StudentUpdate(StudentBase):
    pass

class StudentResponse(StudentBase):
    student_id: int

    class Config:
        from_attributes = True