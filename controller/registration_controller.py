from fastapi import APIRouter, Body, Depends
from database import SessionLocal
from models.customer import Customer
from schemas import CustomerCreate
from utils.password_utils import Hasher, Token
from sqlalchemy import update
import jwt
import requests
from settings import settings
from services.registration_service import RegistrationService
from sqlalchemy.orm import Session
from database import get_db


#For oauth
from fastapi.responses import RedirectResponse
import urllib.parse

registration_router = APIRouter()


@registration_router.post("/sign_up")

# The params is assigned to user variable, the params is converted to dict and ... expects that there should be params. Else it will throw 422
def sign_up(user: CustomerCreate, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.email == user.email).first()

    if customer is None:
        # To access a dict
        # new_customer = Customer(email = user.get('email'), username = user.get('username'), full_name = user.get('full_name'), 
        #                         location = user.get('location'), address = user.get('address'), phone_number = user.get('phone_number'))

        new_customer = Customer(email = user.email, username = user.username, full_name = user.full_name, location = user.location,
                                 address = user.address, phone_number = user.phone_number)
        
        try:
            db.add(new_customer)
            db.commit()
            db.refresh(new_customer)
            return new_customer
        finally:
            # Session should be closed after every transaction since these are temporary connections to db. If not closed it will raise too many connections.
            db.close()
    else:
        return customer
    
@registration_router.get("/login")    
def login(email: str, password: str,  db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.email == email).first() or db.query(Customer).filter(Customer.username == email).first()

    if customer:
        result = Hasher.verify_password(password, customer.hashed_password)
        if result == True:
            access_token = Token.create_access_token(data={"sub": customer.username})

            if customer.refresh_token is not None:
                return {"access_token": access_token}
            else:
                refresh_token = Token.create_refresh_token(data={"sub": customer.username})
                customer.refresh_token = refresh_token
                db.commit()
                db.refresh(customer)

                return {"access_token": access_token, "refresh_token": refresh_token}
        else:
            return "Password is incorrect"
    else:
        return "Customer Not found"    
    

@registration_router.get("/refresh_token")
def refresh_token(refresh_token: str, email: str, db: Session = Depends(get_db)):
    try:
        customer = db.query(Customer).filter(Customer.email == email).first()

        if refresh_token == customer.refresh_token:
            valid = Token.check_valid_token(refresh_token)

            if valid == True:
                access_token = Token.create_access_token(data={"sub": customer.username})
                return {"access_token": access_token}
            else:
                return {"message": "Refresh token is expired. Please log in again."}

    except: 
        raise    


@registration_router.get("/login/google")
def login_with_google():
    print("settings.client_id", settings.client_id)
    google_auth_endpoint = "https://accounts.google.com/o/oauth2/v2/auth"

    params = {
        "client_id": settings.client_id,
        "redirect_uri": settings.redirect_uri,
        "response_type": "code",
        "scope": "openid email profile" , # To get these details
        "access_type": "offline",   # ★ for refresh token
        "prompt": "consent"         # ★ ensures Google returns refresh token
    }   

    url = google_auth_endpoint + "?" + urllib.parse.urlencode(params)
    return RedirectResponse(url) # This will show the login with google page

@registration_router.get("/auth/google/callback")
def google_callback(code: str, db: Session = Depends(get_db)):

    token_url = "https://oauth2.googleapis.com/token"

    data = {
        "code": code,
        "client_id": settings.client_id,
        "client_secret": settings.client_secret,
        "redirect_uri": settings.redirect_uri,
        "grant_type": "authorization_code",
    }
    
    token_response = requests.post(token_url, data=data)
    tokens = token_response.json()

    claims = jwt.decode(
    tokens["id_token"],
    options={"verify_signature": False}   # disable verification
    )

    customer = RegistrationService.create_customer_from_oauth(claims, db)

    return customer
