from sqlalchemy import Column, Integer, String, VARCHAR, DateTime, CheckConstraint, ForeignKey
from datetime import datetime
from database import Base
from sqlalchemy.orm import relationship

class ServiceProvider(Base):
     __tablename__ = "service_providers"

     id = Column(Integer, primary_key=True, index=True)
     name = Column(String, nullable=False)
     location = Column(String)
     rating = Column(Integer, CheckConstraint("rating <= 5"), nullable=False, default=0)

     services = relationship("Service", back_populates="service_provider")
     bookings = relationship("Booking", back_populates="service_provider")
     employees = relationship("Employee", back_populates="service_provider")




