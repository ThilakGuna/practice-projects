from database import SessionLocal
from models import *
from object_json.employee import EmployeeResponse
from object_json.service_provider import ServiceProviderResponse
from object_json.service import ServiceResponse
from datetime import datetime
from sqlalchemy import select, outerjoin, func, update

session = SessionLocal()

# Update
# session.query(Service).filter(Service.id == 2).update({ Service.service_provider_id : 1})
# session.commit()

#Update mutiple columns
# ids = [20, 21]
# statement = update(Booking).where(Booking.id.in_(ids)).values(total_cost= 4000)
# session.execute(statement)
# session.commit()


#Get with simple relationships ( To pick the services of a service provider)
# services = session.query(ServiceProvider).filter(ServiceProvider.id == 1).first().services
# print("services", services)
# for service in services:
#     print("service", service)



# Delete a record
# employee = session.query(Employee).filter(Employee.id == 2).first()
# session.delete(employee)
# session.commit()


# To check employee bookings
# employees = session.query(Service).filter(Service.id == 1, Service.service_provider_id == 1).first().employees  
# for employee in employees:
#     print(employee)

#to check bookings
# bookings = session.query(Employee).filter(Employee.id == 9).first().bookings
# print(bookings)


# new_booking = Booking(service_provider_id=1, service_id= 1, status="pending", customer_id=1, customer_address="karur", employee_id=12,
#                       start_time= "2025-11-07T19:00:00", end_time="2025-11-07T23:00:00")
# session.add(new_booking)
# session.commit()

# print(new_booking.id)



#Joins

# Inner join
# statement = select(Customer, Booking).join(Customer.bookings).where(Booking.id >= 20)
# rows = session.execute(statement).all()

# for customer, booking in rows:
#     print(customer.id)
#     print(booking.id)


#Left outer join
# statement = select(Customer, Booking).select_from(outerjoin(Customer, Booking, Customer.id == Booking.customer_id))
# values = session.execute(statement).all()

# for value in values:
#     print(value)


# Multiple table joins with relationship
# statement = select(Customer, Booking, Service, ServiceProvider).join(Customer.bookings, isouter=True).join(Booking.service, isouter=True).join(Service.service_provider, isouter=True)
# values = session.execute(statement).all()

# for value in values:
#     print(value)




#Aggregate functions:

# COUNT
#COUNT FOR A SINGLE TABLE
# statement = select(func.count(Customer.id))
# value = session.execute(statement).scalar_one()
# print(value)


#Count with joins
# statement = select(Customer.email, func.count(Booking.id)).join(Customer.bookings, isouter=True).group_by(Customer.id)
# values = session.execute(statement).all()
# print(values)



#SUM

#Sum with single table
# statement = select(func.sum(Booking.total_cost))
# value = session.execute(statement).scalar_one()
# print(value)


#Sum with joins
# statement = select(Customer.username, func.sum(Booking.total_cost).label("booking_cost")).join(Customer.bookings).group_by(Customer.id)
# values = session.execute(statement).all()
# print(values)


#AVERAGE

#Average with single table
# statement = select(func.avg(Booking.total_cost))
# value = session.execute(statement).scalar_one()
# print(value)


#Average with joins
# statement = select(Customer.username, func.avg(Booking.total_cost)).join(Customer.bookings).group_by(Customer.id)
# values = session.execute(statement).all()
# print(values)



# MINIMUM
#Minimum with single table


#Minimum with joins
# statement = select(Customer.username, func.min(Booking.total_cost)).join(Customer.bookings).group_by(Customer.id)
# values = session.execute(statement).all()
# print(values)


# Multiple records update
ids = [7,1]
statement = update(Customer).where(Customer.id.in_(ids)).values(role="USER")
session.execute(statement)
session.commit()



