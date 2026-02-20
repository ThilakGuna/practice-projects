from fastapi import APIRouter, Depends
from database import get_db
from models.customer import Customer
from services.admin_service import get_role
from sqlalchemy.orm import Session

admin_router = APIRouter()

@admin_router.get("/welcome_to_admin")
def welcome_to_admin(role: str = Depends(get_role), db: Session = Depends(get_db)):
      return "Welcome to Admin"