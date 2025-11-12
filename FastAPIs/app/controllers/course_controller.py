from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from app.models.course_model import CourseMaster
from app.models.institute_model import InstituteMaster
from app.models.course_main_model import CourseMain
from app.schemas.course_schema import CourseCreate


def get_all_courses(db: Session):
    try:
        return db.query(CourseMaster).all()
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching courses: {str(e)}"
        )


def get_course_by_id(db: Session, course_id: int):
    try:
        course = db.query(CourseMaster).filter(CourseMaster.course_id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        return course
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching course: {str(e)}"
        )


def create_course(db: Session, course: CourseCreate):
    try:
        new_course = CourseMaster(**course.dict())
        db.add(new_course)
        db.commit()
        db.refresh(new_course)
        return new_course
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating course: {str(e)}"
        )


def update_course(db: Session, course_id: int, updated_data: CourseCreate):
    try:
        course = db.query(CourseMaster).filter(CourseMaster.course_id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        for key, value in updated_data.dict().items():
            setattr(course, key, value)
        db.commit()
        db.refresh(course)
        return course
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating course: {str(e)}"
        )


def delete_course(db: Session, course_id: int):
    try:
        course = db.query(CourseMaster).filter(CourseMaster.course_id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        db.delete(course)
        db.commit()
        return True
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting course: {str(e)}"
        )


def get_courses_with_details(db: Session):
    try:
        results = (
            db.query(
                InstituteMaster.institute_name,
                CourseMain.course_main_name,
                CourseMain.course_duration,
                CourseMain.duration_type,
                CourseMain.course_mode,
                CourseMain.course_type.label("main_course_type"),
                CourseMaster.course_name,
                CourseMaster.course_order,
                CourseMaster.fee_applied,
            )
            .join(CourseMain, CourseMaster.main_course_id == CourseMain.main_course_id)
            .join(InstituteMaster, CourseMaster.inst_id == InstituteMaster.id)  
            .all()
        )
        return results

    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching course details: {str(e)}"
        )