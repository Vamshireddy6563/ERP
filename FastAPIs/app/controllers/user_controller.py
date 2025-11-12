from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.user_model import UserMaster
from app.schemas.user_schema import UserCreate, UserUpdate


def convert_to_list(data):
    if not data:
        return []
    if isinstance(data, list):
        return [int(x) for x in data if str(x).isdigit()]
    if isinstance(data, str):
        return [int(x) for x in data.split(",") if x.strip().isdigit()]
    return []


def create_user(db: Session, user: UserCreate):
    try:
        
        user_dict = user.dict()
        user_dict["alloted_campus_ids"] = ",".join(map(str, user_dict.get("alloted_campus_ids", [])))
        user_dict["alloted_inst_ids"] = ",".join(map(str, user_dict.get("alloted_inst_ids", [])))

        db_user = UserMaster(**user_dict)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        db_user.alloted_campus_ids = convert_to_list(db_user.alloted_campus_ids)
        db_user.alloted_inst_ids = convert_to_list(db_user.alloted_inst_ids)

        return db_user

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user: {str(e)}"
        )


def get_users(db: Session):
    try:
        users = db.query(UserMaster).all()
        if not users:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No users found"
            )
        for user in users:
            user.alloted_campus_ids = convert_to_list(user.alloted_campus_ids)
            user.alloted_inst_ids = convert_to_list(user.alloted_inst_ids)

        return users

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching users: {str(e)}"
        )


def get_user(db: Session, user_id: int):
    try:
        user = db.query(UserMaster).filter(UserMaster.user_id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with ID {user_id} not found"
            )

        user.alloted_campus_ids = convert_to_list(user.alloted_campus_ids)
        user.alloted_inst_ids = convert_to_list(user.alloted_inst_ids)

        return user

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching user: {str(e)}"
        )


def update_user(db: Session, user_id: int, user: UserUpdate):
    try:
        db_user = db.query(UserMaster).filter(UserMaster.user_id == user_id).first()
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with ID {user_id} not found"
            )

        user_data = user.dict(exclude_unset=True)

        if "alloted_campus_ids" in user_data:
            user_data["alloted_campus_ids"] = ",".join(map(str, user_data["alloted_campus_ids"]))
        if "alloted_inst_ids" in user_data:
            user_data["alloted_inst_ids"] = ",".join(map(str, user_data["alloted_inst_ids"]))

        for key, value in user_data.items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
        db_user.alloted_campus_ids = convert_to_list(db_user.alloted_campus_ids)
        db_user.alloted_inst_ids = convert_to_list(db_user.alloted_inst_ids)

        return db_user

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating user: {str(e)}"
        )


def delete_user(db: Session, user_id: int):
    try:
        db_user = db.query(UserMaster).filter(UserMaster.user_id == user_id).first()
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with ID {user_id} not found"
            )

        db_user.user_status = "Inactive"
        db.commit()
        db.refresh(db_user)
        return {"message": f"User with ID {user_id} marked as Inactive"}

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting user: {str(e)}"
        )

def get_user_by_email(db: Session, user_email: str):
    try:
        user = db.query(UserMaster).filter(UserMaster.user_email == user_email).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with email {user_email} not found"
            )

        user.alloted_campus_ids = convert_to_list(user.alloted_campus_ids)
        user.alloted_inst_ids = convert_to_list(user.alloted_inst_ids)

        return user

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching user: {str(e)}"
        )