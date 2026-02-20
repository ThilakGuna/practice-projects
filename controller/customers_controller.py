from fastapi import APIRouter, status, HTTPException, Depends
from database import get_db
from models import *
from object_json.customer import *
from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from services.customer_service import CustomerService
from fastapi.security import OAuth2PasswordBearer



customer_router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


@customer_router.get("/")
def get_test():
    return "Welcome"

@customer_router.get("/get_customer/{customer_id}", response_model=CustomerOutput)
async def get_customer(customer_id: int, db: Session = Depends(get_db)):
    print("into get customer")
    customer = CustomerService.get_customer_by_id(db, customer_id)
    return customer



@customer_router.get("/service_providers")
def get_service_providers(db: Session = Depends(get_db)):
    service_providers = db.query(ServiceProvider).all()
    return service_providers

@customer_router.get("/services")
def get_services(service_provider_id: int, db: Session = Depends(get_db)):
    services = db.query(ServiceProvider).filter(ServiceProvider.id == service_provider_id).first().services
    return services


# To return a list of customers, use list[CustomerOutput]. This returns an array of json
# Mentioning status_code=status.HTTP_201_CREATED in decorator will send 201 everytime
# To send other status codes, raise exception and add other status codes.
@customer_router.post("/create_customer", response_model=CustomerOutput, status_code=status.HTTP_201_CREATED)
def create_customer(customer: CustomerInput, db: Session = Depends(get_db)):
    try:
        new_customer = Customer(username=customer.username, email=customer.email, full_name=customer.full_name,
                                location=customer.location, address=customer.address, phone_number=customer.phone_number)
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)
    except IntegrityError as e:    
        db.rollback()
        raise HTTPException(status_code=409, detail="User already exists")

    return new_customer


@customer_router.get("/current_customer")
def get_current_customer(token: str = Depends(oauth2_scheme)):
    print("tokenn", token)



