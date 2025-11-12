from pydantic import BaseModel

class FeeMainMasterBase(BaseModel):
    main_fee_name: str
    fee_code: str
    one_time_fee: bool = False
    partial_fee_allowed: bool = False
    transferable: bool = False

class FeeMainMasterCreate (FeeMainMasterBase):
    pass
    
class FeeMainMasterUpdate (FeeMainMasterBase):
    pass

class FeeMainMasterResponse(FeeMainMasterBase):
    fee_main_master_id: int
        
    class Config:
        from_attributes  = True