from fastapi import FastAPI
from app.database import Base, engine
from app.routes import  society_router, institute_router, year_router, hostel_router, campus_router, user_router, user_role_router, subject_router, course_main_router, section_router, academic_to_comp_map_router,fee_master_router, fee_main_master_router, fee_structure_router, vehicle_route_router,vehicle_stops_router,floor_master_router,room_master_router,vehicle_master_router,student_admission_router, student_personal_info_router, student_fee_details_router, item_master_router

from app.routes import item_group_router
from fastapi.middleware.cors import CORSMiddleware
from app.routes import course_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="School ERP API")

origins = [
    "http://localhost:4200"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # Only allow your Angular app
    allow_credentials=True,
    allow_methods=["*"],         # GET, POST, PUT, DELETE...
    allow_headers=["*"],         # All headers
)

app.include_router(user_router.router)
app.include_router(society_router.router)
app.include_router(institute_router.router)
app.include_router(year_router.router)
app.include_router(hostel_router.router)
app.include_router(user_role_router.router)
app.include_router(campus_router.router)
app.include_router(subject_router.router)
app.include_router(course_router.router)
app.include_router(course_main_router.router)
app.include_router(section_router.router)
app.include_router(academic_to_comp_map_router.router)
app.include_router(fee_master_router.router)
app.include_router(fee_main_master_router.router)
app.include_router(fee_structure_router.router)
app.include_router(vehicle_route_router.router) 
app.include_router(vehicle_stops_router.router)      
app.include_router(floor_master_router.router)
app.include_router(room_master_router.router)
app.include_router(vehicle_master_router.router)
app.include_router(student_admission_router.router)
app.include_router(student_personal_info_router.router)
app.include_router(item_group_router.router)
app.include_router(student_fee_details_router.router)
app.include_router(item_master_router.router)

