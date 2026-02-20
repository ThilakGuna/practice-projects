from database import Base
import enum
from sqlalchemy import Column, Integer, String, VARCHAR, DateTime, ForeignKey, Enum, Numeric, Time
from datetime import datetime
from sqlalchemy.orm import relationship
from models.service_provider import ServiceProvider
from models.service import Service


class BookingStatus(enum.Enum):
    pending = "pending"
    confirmed = "confirmed"
    cancelled = "cancelled"
    completed = "completed"



class Booking(Base):

    __tablename__ = "bookings"


    id = Column(Integer, primary_key=True, index=True)
    service_provider_id = Column(Integer, ForeignKey("service_providers.id"))
    service_id = Column(Integer, ForeignKey("services.id"), nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.pending, nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    customer_address = Column(VARCHAR)
    comments = Column(String)
    total_cost = Column(Numeric(10, 2))
    employee_id = Column(Integer, ForeignKey("employees.id"))
    start_time = Column(DateTime)
    end_time = Column(DateTime)

    service_provider = relationship("ServiceProvider", back_populates="bookings")
    service = relationship("Service", back_populates="bookings")
    customer = relationship("Customer", back_populates="bookings")
    employee = relationship("Employee", back_populates="bookings")

