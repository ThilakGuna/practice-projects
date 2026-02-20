from database import SessionLocal
from fastapi import APIRouter, Depends
from models.service_provider import ServiceProvider
from sqlalchemy.orm import Session
from database import get_db

service_provider_router = APIRouter()

@service_provider_router.post("/create_service_provider")
def create_service_provider(service_provider: dict, db: Depends = (Session(get_db))):
    new_service_provider = ServiceProvider(name = service_provider["name"], location = service_provider["location"])
    db.add(new_service_provider)
    db.commit()
    db.refresh(new_service_provider)

    return new_service_provider
