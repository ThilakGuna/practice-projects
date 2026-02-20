from fastapi import APIRouter
from database import SessionLocal
from models.booking import Booking
from sqlalchemy import insert
from services.booking_service import *
from object_json.booking import *
from celery_jobs.booking_email import send_booking_email
from models.customer import Customer
from fastapi import Header, Body
from database import get_db
from sqlalchemy.orm import Session
from fastapi import Depends


booking_router = APIRouter()

@booking_router.post("/create_booking")
def create_booking(payload: CreateBooking, db: Session = Depends(get_db)):
    available_employee = check_employee_availability(payload.service_provider_id, payload.service_id, payload.start_time, payload.end_time)

    print("available_employee", available_employee)
    if available_employee is not None:
        print("into available_employee is not none")
        new_booking = Booking(service_provider_id = payload.service_provider_id, service_id = payload.service_id, customer_id = payload.customer_id
                          , customer_address = payload.customer_address, status = payload.status, employee_id = available_employee.id, 
                          start_time = payload.start_time, end_time = payload.end_time)
    
        db.add(new_booking)
        db.commit()
        db.refresh(new_booking)

        customer = new_booking.customer

        send_booking_email.apply_async(kwargs={"email": customer.email, "name":customer.username, "booking_id": new_booking.id}, countdown=60, queue="default")

        return new_booking

    else:
        return "Employees are occupied"
    
    

