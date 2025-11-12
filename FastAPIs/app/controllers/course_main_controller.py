from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.models.course_main_model import CourseMain
from app.schemas.course_main_schema import CourseMainCreate, CourseMainUpdate
from app.models.course_model import CourseMaster  
from app.schemas.course_schema import CourseCreate



def get_all_courses(db: Session, skip: int = 0, limit: int = 10):
    try:
        courses = db.query(CourseMain).offset(skip).limit(limit).all()
        return courses
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching courses main: {str(e)}"
        )


def get_course_by_id(db: Session, course_id: int):
    try:
        course = db.query(CourseMain).filter(CourseMain.main_course_id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        return course
    except SQLAlchemyError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching course main by ID: {str(e)}"
        )
def generate_course_masters(db: Session, course_main, course_duration: int):
    for i in range(course_duration):
        master_course_data = CourseCreate(
            main_course_id=course_main.main_course_id,
            course_name=f"{course_main.course_main_name} - {i+1}",
            course_order=i+1,
            inst_id=course_main.inst_id,
            course_type=course_main.course_type,
            fee_applied=course_main.fee_applied,
            duration_type=course_main.duration_type,
            course_fullname=f"{course_main.full_course_name} - {i+1}"
        )
        db_course_master = CourseMaster(**master_course_data.dict())
        db.add(db_course_master)
    db.commit()


def create_course(db: Session, course_main: CourseMainCreate):
    try:
        db_course_main = CourseMain(**course_main.dict())
        db.add(db_course_main)
        db.commit()
        db.refresh(db_course_main)

        generate_course_masters(db, db_course_main, course_main.course_duration)

        return db_course_main
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating CourseMain & CourseMaster: {str(e)}"
        )


def update_course(db: Session, course_id: int, course: CourseMainUpdate):
    try:
        db_course = db.query(CourseMain).filter(CourseMain.main_course_id == course_id).first()
        if not db_course:
            raise HTTPException(status_code=404, detail="Course not found")

        for key, value in course.dict().items():
            setattr(db_course, key, value)
        db.commit()
        db.refresh(db_course)
        return db_course
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating course main: {str(e)}"
        )


def delete_course(db: Session, course_id: int):
    try:
        db_course = db.query(CourseMain).filter(CourseMain.main_course_id == course_id).first()
        if not db_course:
            raise HTTPException(status_code=404, detail="Course not found")

        db.delete(db_course)
        db.commit()
        return {"message": "Course deleted successfully"}
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting course main: {str(e)}"
        )
