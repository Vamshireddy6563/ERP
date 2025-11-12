from pydantic import BaseModel

class AcademicToCompMapBase(BaseModel):
    academic_id: int
    compt_id: int

class AcademicToCompMapCreate(AcademicToCompMapBase):
    pass

class AcademicToCompMapUpdate(AcademicToCompMapBase):
    pass

class AcademicToCompMapOut(AcademicToCompMapBase):
    id: int

    class Config:
        from_attributes = True