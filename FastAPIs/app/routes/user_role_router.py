from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.controllers.user_role_controller import create_user_role, get_user_roles, get_user_role, update_user_role, delete_user_role
from app.schemas.user_role_schema import UserRoleCreate, UserRoleUpdate, UserRoleOut
router = APIRouter(
    prefix="/user_roles",
   tags=["UserRoles"]
)
@router.post("/", response_model=UserRoleOut)
def create_new_user_role(user_role: UserRoleCreate, db: Session = Depends(get_db)):
    db_user_role = create_user_role(db, user_role)
    return db_user_role 
@router.get("/", response_model=list[UserRoleOut])
def read_user_roles(db: Session = Depends(get_db)):
    return get_user_roles(db)

@router.get("/{role_id}", response_model=UserRoleOut)
def read_user_role(role_id: int, db: Session = Depends(get_db)):
    db_user_role = get_user_role(db, role_id)
    if not db_user_role:
        raise HTTPException(status_code=404, detail="User Role not found")
    return db_user_role
@router.put("/{role_id}", response_model=UserRoleOut)
def update_existing_user_role(role_id: int, user_role: UserRoleUpdate, db: Session = Depends(get_db)):
    db_user_role = update_user_role(db, role_id, user_role)
    if not db_user_role:
        raise HTTPException(status_code=404, detail="User Role not found")
    return db_user_role
@router.delete("/{role_id}", response_model=dict)
def delete_existing_user_role(role_id: int, db: Session = Depends(get_db)):
    db_user_role = delete_user_role(db, role_id)
    if not db_user_role:
        raise HTTPException(status_code=404, detail="User Role not found")
    return {"detail": "User Role deleted successfully"}