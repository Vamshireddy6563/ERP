from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.item_group_model import ItemGroup
from app.schemas.item_group_schema import ItemGroupCreate, ItemGroupUpdate

def create_item_group(db: Session, item_group: ItemGroupCreate):
    new_group = ItemGroup(
        item_group_name=item_group.item_group_name,
        item_society_id=item_group.item_society_id
    )
    db.add(new_group)
    db.commit()
    db.refresh(new_group)
    return new_group

def get_all_item_groups(db: Session):
    return db.query(ItemGroup).all()

def get_item_group_by_id(db: Session, item_group_id: int):
    group = db.query(ItemGroup).filter(ItemGroup.item_group_id == item_group_id).first()
    if not group:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item group not found")
    return group

def update_item_group(db: Session, item_group_id: int, updated_data: ItemGroupUpdate):
    group = db.query(ItemGroup).filter(ItemGroup.item_group_id == item_group_id).first()
    if not group:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item group not found")

    group.item_group_name = updated_data.item_group_name
    group.item_society_id = updated_data.item_society_id
    db.commit()
    db.refresh(group)
    return group

def delete_item_group(db: Session, item_group_id: int):
    group = db.query(ItemGroup).filter(ItemGroup.item_group_id == item_group_id).first()
    if not group:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item group not found")

    db.delete(group)
    db.commit()
    return {"message": "Item group deleted successfully"}
