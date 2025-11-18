from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

app = FastAPI(title="Student Registration with Twilio SMS")
'''

TWILIO_ACCOUNT_SID = "ACccd4f1070c58b3abfbef8f077a80fbe9"
TWILIO_AUTH_TOKEN = "2abdb9ff9b0a5853af2e45b4c9ccb5f4"
TWILIO_PHONE_NUMBER = "+15676676082"'''

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

DATABASE_URL = "mysql+pymysql://root:@localhost:3306/student_reg_db"

engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(100))
    phone = Column(String(20))
    course = Column(String(50))
    status = Column(String(50))  

Base.metadata.create_all(bind=engine)

class StudentRegistration(BaseModel):
    name: str
    email: str
    phone: str
    course: str


@app.post("/register")
async def register_student(payload: StudentRegistration):
   
    db = SessionLocal()
    try:
        print(f"Received registration: {payload.model_dump()}", flush=True)

       
        student = Student(
            name=payload.name,
            email=payload.email,
            phone=payload.phone,
            course=payload.course,
            status="Registered"
        )
        db.add(student)
        db.commit()
        db.refresh(student)

        message_body = f"Hello {payload.name}, you have successfully registered for {payload.course}!"
        msg = client.messages.create(
            body=message_body,
            from_=TWILIO_PHONE_NUMBER,
            to=payload.phone
        )

        student.status = "SMS Sent"
        db.commit()
        print(f"Student registered: {student.name}, Message SID={msg.sid}", flush=True)

        return {
            "status": "success",
            "student_id": student.id,
            "name": student.name,
            "course": student.course,
            "sms_status": msg.status,
            "message_sid": msg.sid
        }

    except TwilioRestException as e:
        print(f"Twilio Error: {e}", flush=True)
        return JSONResponse(content={"error": str(e)}, status_code=400)

    finally:
        db.close()

@app.get("/students")
def get_students():
    db = SessionLocal()
    students = db.query(Student).all()
    db.close()

    return [
        {
            "id": s.id,
            "name": s.name,
            "email": s.email,
            "phone": s.phone,
            "course": s.course,
            "status": s.status
        }
        for s in students
    ]
