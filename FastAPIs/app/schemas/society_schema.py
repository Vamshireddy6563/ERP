from pydantic import BaseModel

class SocietyBase(BaseModel):
    society_name: str
    address: str | None = None
    soc_short_code: str | None = None
    gstin: str | None = None
    societylabel: str | None = None

class SocietyCreate(SocietyBase):
    pass

class SocietyResponse(SocietyBase):
    id: int

    class Config:
        from_attributes = True
