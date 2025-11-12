from pydantic import BaseModel

class FeeMasterBase(BaseModel):
    fee_main_master_id: int
    fee_name: str
    fee_shortcode: str
    concession: bool = False
    fine_applied: bool = False
    refundable: bool = False
    is_material: bool = False
    feesociety_id: int | None = None
    feegst: float = 0.00
    feegstcat: str | None = None

class FeeMasterCreate (FeeMasterBase):
    pass
    
class FeeMasterUpdate (FeeMasterBase):
    pass

class FeeMasterResponse(FeeMasterBase):
    fee_master_id: int
    
class FeeMasterDetailResponse(BaseModel):
    fee_name: str
    main_fee_name: str
    society_name: str

    class Config:
        from_attributes = True   
