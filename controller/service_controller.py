from fastapi import APIRouter, Depends
from database import SessionLocal
from models.service import Service
from sqlalchemy.orm import Session
from database import get_db

service_router = APIRouter()

@service_router.post("/create_service")
def create_service(service: dict, db: Session = Depends(get_db)):
    new_service = Service(name = service["name"])
    db.add(new_service)
    db.commit()
    db.refresh(new_service)
    return new_service

@service_router.get("/list_of_services")
def list_of_services(db: Session = Depends(get_db)):
    services = db.query(Service).all()
    return services
    
