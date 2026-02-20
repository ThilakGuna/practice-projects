from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from dotenv import load_dotenv
import os
from database import SessionLocal
from models.customer import Customer
from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db


load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def get_role(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
      try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            username = payload.get("sub")

            user = db.query(Customer).filter(Customer.username == username).first()

            if user.role != "ADMIN":
                  raise
      except:
            raise HTTPException(status_code=401, detail="You are not authorized to perform this action")