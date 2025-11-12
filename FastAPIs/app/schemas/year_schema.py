from pydantic import BaseModel
from datetime import date, datetime

class YearBase(BaseModel):
    year_type: int
    year_name: str
    year_start: date
    year_end: date
    student_year: str | None = None
    current_year: int
    year_code: str

class YearCreate(YearBase):
    pass

class YearUpdate(YearBase):
    pass

class YearOut(YearBase):
    year_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
