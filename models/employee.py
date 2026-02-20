from sqlalchemy import Column, Integer, String, VARCHAR, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    contact_number = Column(String(20), nullable=False, unique=True)
    profile_picture = Column(String)
    service_provider_id = Column(Integer, ForeignKey("service_providers.id"))
    service_id = Column(Integer, ForeignKey("services.id"))
    email = Column(String, unique=True)
    address = Column(String)

    service_provider = relationship("ServiceProvider", back_populates="employees") 
    bookings = relationship("Booking", back_populates="employee")
    service = relationship("Service", back_populates="employees")


