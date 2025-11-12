from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import SQLAlchemyError
from app.models.subject_model import SubjectMaster
from app.schemas.subject_schema import SubjectCreate, SubjectUpdate
from fastapi import HTTPException, status

def create_subject(db: Session, subject: SubjectCreate):
    try:
        db_subject = SubjectMaster(**subject.dict())
        db.add(db_subject)
        db.commit()
        db.refresh(db_subject)
        return db_subject
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating subject: {str(e)}"
        )


def get_subject(db: Session, subject_id: int, include_related: bool = False):
    try:
        query = db.query(SubjectMaster).filter(SubjectMaster.id == subject_id)
        if include_related:
            query = query.options(joinedload(SubjectMaster.teacher))
        return query.first()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching subject by ID: {str(e)}"
        )


def list_subjects(db: Session, include_related: bool = False):
    try:
        query = db.query(SubjectMaster)
        if include_related:
            query = query.options(joinedload(SubjectMaster.teacher))
        return query.all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching subjects: {str(e)}"
        )


def update_subject(db: Session, subject_id: int, subject_update: SubjectUpdate):
    try:
        subject = get_subject(db, subject_id, include_related=False)
        if subject:
            for key, value in subject_update.dict(exclude_unset=True).items():
                setattr(subject, key, value)
            db.commit()
            db.refresh(subject)
        return subject
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating subject: {str(e)}"
        )


def delete_subject(db: Session, subject_id: int):
    try:
        subject = get_subject(db, subject_id, include_related=False)
        if subject:
            db.delete(subject)
            db.commit()
        return subject
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting subject: {str(e)}"
        )
