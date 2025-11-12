from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.user_roles_model import UserRoleMaster
from app.schemas.user_role_schema import UserRoleCreate, UserRoleUpdate


def create_user_role(db: Session, user_role: UserRoleCreate):
    try:
        db_user_role = UserRoleMaster(**user_role.dict())
        db.add(db_user_role)
        db.commit()
        db.refresh(db_user_role)
        return db_user_role
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user role: {str(e)}"
        )


def get_user_roles(db: Session):
    try:
        return db.query(UserRoleMaster).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching user roles: {str(e)}"
        )


def get_user_role(db: Session, role_id: int):
    try:
        user_role = db.query(UserRoleMaster).filter(UserRoleMaster.id == role_id).first()
        if not user_role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User role with ID {role_id} not found"
            )
        return user_role
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching user role by ID: {str(e)}"
        )


def update_user_role(db: Session, role_id: int, user_role: UserRoleUpdate):
    try:
        db_user_role = db.query(UserRoleMaster).filter(UserRoleMaster.id == role_id).first()
        if not db_user_role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User role with ID {role_id} not found"
            )

        for key, value in user_role.dict().items():
            setattr(db_user_role, key, value)
        db.commit()
        db.refresh(db_user_role)
        return db_user_role
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating user role: {str(e)}"
        )


def delete_user_role(db: Session, role_id: int):
    try:
        db_user_role = db.query(UserRoleMaster).filter(UserRoleMaster.id == role_id).first()
        if not db_user_role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User role with ID {role_id} not found"
            )

        db.delete(db_user_role)
        db.commit()
        return {"message": f"User role with ID {role_id} deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting user role: {str(e)}"
        )
