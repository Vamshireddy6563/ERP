from pydantic import BaseModel

class InstituteBase(BaseModel):
    institute_name: str
    short_code: str | None = None

class InstituteCreate(InstituteBase):
    pass

class InstituteResponse(InstituteBase):
    id: int

    class Config:
       from_attributes = True
