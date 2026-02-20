from database import SessionLocal
from models import *
from sqlalchemy import or_, and_
from fastapi import Depends
from database import get_db
from sqlalchemy.orm import Session



def check_employee_availability(service_provider_id, service_id, start_time, end_time, db: Session = Depends(get_db)):
    print(service_provider_id, service_id, start_time, end_time)

    employees = (db.query(Service).filter(Service.id == service_id,Service.service_provider_id == service_provider_id)
        .first().employees)
    

    if employees is None:
        return "No employees found for this service"
    else:
        for employee in employees:
            print("start_time", start_time, "end_time", end_time)
            
            booking = db.query(Booking).filter(Booking.employee_id == employee.id, Booking.start_time < end_time, Booking.end_time > start_time).first()

            print("booking", booking)
 
            if booking is None:
                return employee
