from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from app.models.fee_structure_model import FeeStructure
from app.schemas.fee_structure_schema import FeeStructureCreate
from sqlalchemy import select
from app.models.course_model import CourseMaster
from app.models.campus_model import CampusMaster
from app.models.institute_model import InstituteMaster
from app.models.fee_main_master_model import FeeMainMaster
from app.models.fee_master_model import FeeMaster


# ---------- BASIC CRUD ----------
def get_all_structures(db: Session):
    try:
        return db.query(FeeStructure).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching fee structures: {str(e)}"
        )


def get_structure_by_id(db: Session, structure_id: int):
    try:
        structure = db.query(FeeStructure).filter(FeeStructure.id == structure_id).first()
        if not structure:
            raise HTTPException(status_code=404, detail="Fee Structure not found")
        return structure
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching fee structure: {str(e)}"
        )


def create_structure(db: Session, fee_structure: FeeStructureCreate):
    try:
        new_structure = FeeStructure(**fee_structure.dict())
        db.add(new_structure)
        db.commit()
        db.refresh(new_structure)
        return new_structure
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating fee structure: {str(e)}"
        )


def update_structure(db: Session, structure_id: int, updated_data: FeeStructureCreate):
    try:
        structure = db.query(FeeStructure).filter(FeeStructure.id == structure_id).first()
        if not structure:
            raise HTTPException(status_code=404, detail="Fee Structure not found")

        for key, value in updated_data.dict().items():
            setattr(structure, key, value)

        db.commit()
        db.refresh(structure)
        return structure
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating fee structure: {str(e)}"
        )


def delete_structure(db: Session, structure_id: int):
    try:
        structure = db.query(FeeStructure).filter(FeeStructure.id == structure_id).first()
        if not structure:
            raise HTTPException(status_code=404, detail="Fee Structure not found")

        db.delete(structure)
        db.commit()
        return True
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting fee structure: {str(e)}"
        )


def get_fee_structure_full_details(db: Session):
    try:
        query = (
            db.query(
                InstituteMaster.institute_name,
                CampusMaster.campus_name,
                CourseMaster.course_name,
                FeeMainMaster.main_fee_name,
                FeeMaster.fee_name
            )
            .select_from(FeeStructure)
            .join(CourseMaster, FeeStructure.course_id == CourseMaster.course_id)
            .join(FeeMainMaster, FeeStructure.fee_main_master_id == FeeMainMaster.fee_main_master_id)
            .join(FeeMaster, FeeStructure.fee_master_id == FeeMaster.fee_master_id)
            .join(CampusMaster, FeeStructure.campus_id == CampusMaster.campus_id)
            .join(InstituteMaster, FeeStructure.inst_id == InstituteMaster.id)
        )

        results = query.all()
        return results

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching fee structure details: {str(e)}"
        )
