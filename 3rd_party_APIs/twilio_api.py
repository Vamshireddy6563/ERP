from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
import datetime
from sqlalchemy.orm import sessionmaker
from twilio.rest import Client

'''TWILIO_ACCOUNT_SID = "AC0ffda18c6179b11cdb16fd179661f1f0"
TWILIO_AUTH_TOKEN = "b311354b41b502cdeee27a4d94037da1"
TWILIO_PHONE_NUMBER ="+14482315658"'''

client=Client(TWILIO_ACCOUNT_SID,TWILIO_AUTH_TOKEN)

def send_sms(to: str, message: str):
    client.messages.create(
        body=message,
        from_=TWILIO_PHONE_NUMBER,
        to=to
    )    

app = FastAPI()

DATABASE_URL = "mysql+pymysql://root:@localhost/studentdb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Student(Base):
    __tablename__= "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    age = Column(Integer)
    email = Column(String(150))
    marks = Column(Integer)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)



class StudentCreate(BaseModel):
    name: str
    age: int
    email: str
    marks: int
    phone: str


@app.get("/students/")
def get_students():
    db = SessionLocal()
    students = db.query(Student).all()
    db.close()
    return students


@app.post("/students/")
def create_student(student: StudentCreate):
    db = SessionLocal()
    new_student = Student(
        name=student.name,
        age=student.age,
        email=student.email,
        marks=student.marks,
        created_at=datetime.datetime.now(),
        updated_at=datetime.datetime.now()
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    db.close()
    
    try:
            send_sms(
                to=student.phone,
                message=f"Hi {student.name}, your registration is successful!"
            )

    except Exception as e:
            return {"student": new_student, "sms_error": str(e)}

    return new_student
    
