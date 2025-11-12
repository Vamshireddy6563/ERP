from pydantic import BaseModel
from typing import List, Optional


class UserBase(BaseModel):
    user_name: str
    user_email: str
    user_mobile: str
    permission_id: int
    alloted_campus_ids: Optional[List[int]] = []
    alloted_inst_ids: Optional[List[int]] = []
    campus_id: int
    inst_id: int
    user_status: str | None = "Active"

class UserCreate(UserBase):
    pass
class UserUpdate(UserBase):
    pass
class UserOut(UserBase):
    user_id: int

    class Config:
        from_attributes = True