from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.item_master_model import ItemMaster
from app.schemas.item_master_schema import ItemMasterCreate, ItemMasterUpdate

def get_all_items(db: Session):
    return db.query(ItemMaster).all()

def get_item_by_id(db: Session, item_id: int):
    item = db.query(ItemMaster).filter(ItemMaster.item_id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

def create_item(db: Session, item: ItemMasterCreate):
    db_item = ItemMaster(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_item(db: Session, item_id: int, item: ItemMasterUpdate):
    db_item = get_item_by_id(db, item_id)
    for key, value in item.dict().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

def delete_item(db: Session, item_id: int):
    db_item = get_item_by_id(db, item_id)
    db.delete(db_item)
    db.commit()
    return {"message": "Item deleted successfully"}
