from pydantic import BaseModel

class ItemGroupBase(BaseModel):
    item_group_name: str
    item_society_id: int

class ItemGroupCreate(ItemGroupBase):
    pass

class ItemGroupUpdate(ItemGroupBase):
    pass

class ItemGroupResponse(ItemGroupBase):
    item_group_id: int

    class Config:
        orm_mode = True
