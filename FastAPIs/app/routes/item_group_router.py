from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.controllers import item_group_controller
from app.schemas.item_group_schema import ItemGroupCreate, ItemGroupUpdate, ItemGroupResponse
from typing import List

router = APIRouter(prefix="/item-groups", tags=["Item Group"])

@router.post("/", response_model=ItemGroupResponse)
def create_item_group(item_group: ItemGroupCreate, db: Session = Depends(get_db)):
    return item_group_controller.create_item_group(db, item_group)

@router.get("/", response_model=List[ItemGroupResponse])
def get_all_item_groups(db: Session = Depends(get_db)):
    return item_group_controller.get_all_item_groups(db)

@router.get("/{item_group_id}", response_model=ItemGroupResponse)
def get_item_group_by_id(item_group_id: int, db: Session = Depends(get_db)):
    return item_group_controller.get_item_group_by_id(db, item_group_id)

@router.put("/{item_group_id}", response_model=ItemGroupResponse)
def update_item_group(item_group_id: int, item_group: ItemGroupUpdate, db: Session = Depends(get_db)):
    return item_group_controller.update_item_group(db, item_group_id, item_group)

@router.delete("/{item_group_id}")
def delete_item_group(item_group_id: int, db: Session = Depends(get_db)):
    return item_group_controller.delete_item_group(db, item_group_id)
