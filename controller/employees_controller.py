from database import SessionLocal
from fastapi import APIRouter, Form, UploadFile, File
from models.employee import Employee
import shutil
import uuid
from pathlib import Path
from object_json.employee import EmployeeResponse
from sqlalchemy.orm import Session
from fastapi import Depends
from database import get_db

employee_router = APIRouter()

#Form(...) means that the field is required.
#Form(None) means optional
@employee_router.post("/create_employee", response_model=EmployeeResponse)
def create_employee(name: str= Form(...), contact_number: str= Form(...), profile_image: UploadFile=File(...), service_provider_id: int= Form(...), service_id: int= Form(...), address: str=Form(...), email: str= Form(...), db: Session = Depends(get_db)):
    new_employee = Employee(name = name, contact_number = contact_number, service_provider_id = service_provider_id, service_id = service_id, address = address, email = email)
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    extension = Path(profile_image.filename).suffix

    file_location = f"uploads/user_{new_employee.id}_{uuid.uuid4()}{extension}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(profile_image.file, buffer)

    new_employee.profile_picture = file_location
    db.commit()     

    return new_employee

 