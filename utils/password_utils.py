from passlib.context import CryptContext
import jwt
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os
from database import get_db, SessionLocal
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from models import Customer

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))
REFRESH_TOKEN_EXPIRE_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS"))


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")



class Hasher:

    @staticmethod
    def hash_password(password: str):
        return pwd_context.hash(password)
    
    def verify_password(password: str, hashed_password: str):
        return pwd_context.verify(password, hashed_password)
    


class Token:
    def create_access_token(data: dict):
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        
        return encoded_jwt
    
    def verify_token(token):
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            username = payload.get("sub")
            if username is None:
                raise # To check this
            else:
                user = Token.get_current_user(username)
                return user
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token expired")

        except HTTPException:
            raise HTTPException(status_code=401, detail="Invalid token")


    def get_current_user(username):
        db = SessionLocal()
        user = db.query(Customer).filter(Customer.username == username).first()
        if user is None:
            raise
        else:
            return user
        

    def create_refresh_token(data):
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt

    
    def check_valid_token(token):
        try:
            jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            return True
        except Exception:
            return False



# hashed = Hasher.hash_password("Thilak@1998")
# print(hashed)

# check = Hasher.verify_password("testimgtesting" , "$2b$12$SmXS4rSvmk9MBVjepMYwSePeri9/ZtWdLCxwYbW0RL/GbcKnjv8aO")
# print(check)