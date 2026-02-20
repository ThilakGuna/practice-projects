from sqlalchemy import Column, Integer, String, VARCHAR, DateTime, ForeignKey, Enum, Boolean
from datetime import datetime
from database import Base
from sqlalchemy.orm import relationship
import enum

class Role(enum.Enum):
    ADMIN = "admin"
    USER = "user"


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), unique=True, nullable=False)
    full_name = Column(String(50), nullable=False)
    location = Column(String(50), nullable=True)
    address = Column(String, nullable=True)
    phone_number = Column(String(20), nullable=True, unique=True)
    hashed_password = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    role = Column(Enum(Role))
    refresh_token = Column(String)
    logged_in_with_oauth = Column(Boolean, default=False)
    oauth_provider = Column(String, default="google")

    bookings = relationship("Booking", back_populates="customer")