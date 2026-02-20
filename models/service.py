from sqlalchemy import Column, Integer, String, VARCHAR, DateTime, ForeignKey, Numeric
from datetime import datetime
from database import Base
from sqlalchemy.orm import relationship
from models.service_provider import ServiceProvider



class Service(Base):
     __tablename__ = "services" # To map the table in the db with the service class

     id = Column(Integer, primary_key=True, index=True)
     name = Column(String, nullable=False)
     created_at = Column(DateTime, default=datetime.utcnow)
     service_provider_id = Column(Integer, ForeignKey("service_providers.id"))
     cost_per_hour = Column(Numeric(10, 2))

     service_provider = relationship("ServiceProvider", back_populates="services")
     bookings = relationship("Booking", back_populates="service")
     employees = relationship("Employee", back_populates="service")

     def __repr__(self):
          return f"<Service(id={self.id}, name='{self.name}', service_provider_id='{self.service_provider_id}')>"
     

