from pydantic import BaseModel

class ItemMasterBase(BaseModel):
    item_name: str
    item_code: str
    item_group_id: int
    internal_use: bool = False
    active: bool = True

class ItemMasterCreate(ItemMasterBase):
    pass

class ItemMasterUpdate(ItemMasterBase):
    pass

class ItemMasterResponse(ItemMasterBase):
    item_id: int

    class Config:
        from_attributes = True
