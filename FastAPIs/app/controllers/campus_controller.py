from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.campus_model import CampusMaster
from app.schemas.campus_schema import CampusCreate
from app.models.campus_model import CampusMaster
from app.models.institute_model import InstituteMaster
from app.models.society_model import SocietyMaster
from app.schemas.campus_schema import CampusDetailOut

def create_campus(db: Session, campus: CampusCreate):
    try:
        db_campus = CampusMaster(**campus.dict())
        db.add(db_campus)
        db.commit()
        db.refresh(db_campus)
        return db_campus
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating campus: {str(e)}"
        )


def get_campus(db: Session, campus_id: int):
    try:
        campus = db.query(CampusMaster).filter(CampusMaster.campus_id == campus_id).first()
        if not campus:
            raise HTTPException(status_code=404, detail="Campus not found")
        return campus
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching campus: {str(e)}"
        )


def list_campuses(db: Session):
    try:
        campuses = db.query(CampusMaster).all()
        return campuses
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error listing campuses: {str(e)}"
        )


def update_campus(db: Session, campus_id: int, campus_update: CampusCreate):
    try:
        campus = db.query(CampusMaster).filter(CampusMaster.campus_id == campus_id).first()
        if not campus:
            raise HTTPException(status_code=404, detail="Campus not found")

        for key, value in campus_update.dict().items():
            setattr(campus, key, value)
        db.commit()
        db.refresh(campus)
        return campus
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating campus: {str(e)}"
        )


def delete_campus(db: Session, campus_id: int):
    try:
        campus = db.query(CampusMaster).filter(CampusMaster.campus_id == campus_id).first()
        if not campus:
            raise HTTPException(status_code=404, detail="Campus not found")

        db.delete(campus)
        db.commit()
        return {"message": "Campus deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting campus: {str(e)}"
        )

def list_campus_details(db: Session):
    try:
        results = (
            db.query(
                SocietyMaster.id.label("society_id"),
                SocietyMaster.society_name,
                SocietyMaster.address.label("society_address"),
                InstituteMaster.institute_name,
                CampusMaster.campus_name,
                CampusMaster.campus_incharge,
                CampusMaster.campus_city,
                CampusMaster.campus_address,
                CampusMaster.campus_phone,
            )
            .join(InstituteMaster, CampusMaster.inst_id == InstituteMaster.id)
            .join(SocietyMaster, SocietyMaster.id == CampusMaster.society_id)
            .all()
        )

        campus_details = [
            CampusDetailOut(
                society_id=r.society_id,
                society_name=r.society_name,
                society_address=r.society_address,
                institute_name=r.institute_name,
                campus_name=r.campus_name,
                campus_incharge=r.campus_incharge,
                campus_city=r.campus_city,
                campus_address=r.campus_address,
                campus_phone=r.campus_phone,
            )
            for r in results
        ]
        return campus_details

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching campus details: {str(e)}"
        )