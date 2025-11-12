from sqlalchemy import Column, Integer, String, DECIMAL, Date, ForeignKey
from sqlalchemy.dialects.mysql import TINYINT
from app.database import Base

class StudentFeeDetails(Base):
    __tablename__ = "student_fee_details"

    student_fee_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("student_personal_info.student_id"), nullable=False)
    fee_main_master_id = Column(Integer, ForeignKey("fee_main_master.fee_main_master_id"), nullable=False)
    fee_id = Column(Integer, ForeignKey("fee_master.fee_master_id"), nullable=False)
    inst_id = Column(Integer, ForeignKey("InstituteMaster.id"), nullable=False)
    school_id = Column(Integer, nullable=False)
    campus_id = Column(Integer, ForeignKey("CampusMaster.campus_id"), nullable=False)
    course_id = Column(Integer, ForeignKey("coursemaster.course_id"), nullable=False)
    course_fee = Column(DECIMAL(10, 2), nullable=False)
    fee_conc = Column(DECIMAL(10, 2), default=0.00)
    student_fee = Column(DECIMAL(10, 2), nullable=False)
    term_number = Column(Integer, nullable=False)
    term_amount = Column(DECIMAL(10, 2), nullable=False)
    term_duedate = Column(Date)
    term_due_amount = Column(DECIMAL(10, 2), default=0.00)
    fine = Column(DECIMAL(10, 2), default=0.00)
    year_id = Column(Integer, ForeignKey("yearmaster.year_id"), nullable=False)
    currency_id = Column(Integer, nullable=False)
    max_term = Column(TINYINT, default=3)
    student_status = Column(String(25), default="Active")
    society_id = Column(Integer, ForeignKey("SocietyMaster.id"))
    gstpercent = Column(DECIMAL(5, 2), default=0.00)
    gsttype = Column(String(25), nullable=True)
