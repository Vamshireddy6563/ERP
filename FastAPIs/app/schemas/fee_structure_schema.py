from pydantic import BaseModel
from typing import Optional
from datetime import datetime
class FeeStructureBase(BaseModel):
    fee_main_master_id: int
    fee_master_id: int
    course_id: int
    campus_id: int
    adm_cat_id: Optional[int] = None
    currency_id: Optional[int] = None
    academic_year_id: int
    terms: str
    amount: float = 0.00
    max_conc: float = 0.00
    inst_id: Optional[int] = None
    fsociety_id: Optional[int] = None
    feetax: float = 0.00


class FeeStructureCreate(FeeStructureBase):
    pass


class FeeStructureResponse(FeeStructureBase):
    id: int

    class Config:
        from_attributes = True


class FeeStructureFullDetailOut(BaseModel):
    institute_name: str
    campus_name: str
    course_name: str
    main_fee_name: str
    fee_name: str

    class Config:
        from_attributes = True
