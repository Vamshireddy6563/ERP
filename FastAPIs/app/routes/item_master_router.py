from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.controllers import item_master_controller as controller
from app.schemas.item_master_schema import ItemMasterCreate, ItemMasterUpdate, ItemMasterResponse
from typing import List

router = APIRouter(prefix="/items", tags=["Item Master"])

@router.get("/", response_model=List[ItemMasterResponse])
def get_all_items(db: Session = Depends(get_db)):
    return controller.get_all_items(db)

@router.get("/{item_id}", response_model=ItemMasterResponse)
def get_item_by_id(item_id: int, db: Session = Depends(get_db)):
    return controller.get_item_by_id(db, item_id)

@router.post("/", response_model=ItemMasterResponse)
def create_item(item: ItemMasterCreate, db: Session = Depends(get_db)):
    return controller.create_item(db, item)

@router.put("/{item_id}", response_model=ItemMasterResponse)
def update_item(item_id: int, item: ItemMasterUpdate, db: Session = Depends(get_db)):
    return controller.update_item(db, item_id, item)

@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    return controller.delete_item(db, item_id)