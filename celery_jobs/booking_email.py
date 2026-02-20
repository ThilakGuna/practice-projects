from celery_app import celery_app
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
# from dotenv import load_dotenv
import asyncio
import os
from models import *
from database import SessionLocal
from settings import settings

session = SessionLocal()

# load_dotenv()

conf = ConnectionConfig(
    MAIL_USERNAME=settings.mail_username,
    MAIL_PASSWORD=settings.mail_password,
    MAIL_FROM=settings.mail_from,
    MAIL_PORT=settings.mail_port,
    MAIL_SERVER=settings.mail_server,
    MAIL_STARTTLS=settings.mail_starttls,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    TEMPLATE_FOLDER='templates'
)

@celery_app.task  
def send_booking_email(email: str, name: str, booking_id: int):
    print("into send_booking_email")

    booking = session.query(Booking).filter(Booking.id == booking_id).first()

    print("booking", booking)
    
    message = MessageSchema(
        subject="Welcome To Fixify.",
        recipients=[email],
        template_body={"name": name, "booking": booking},
        subtype=MessageType.html
    )

    print("affter_message", booking.id, booking.employee.name)

    fm = FastMail(conf)

    asyncio.run(fm.send_message(message, template_name="email_template.html"))

    return "Email Sent"
