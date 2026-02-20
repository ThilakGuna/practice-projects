from models import Customer
from fastapi import APIRouter, status, HTTPException, Depends, Request
from database import get_db
from fastapi import Depends
from sqlalchemy.orm import Session
import asyncio
from services.customer_service import CustomerService

asyncio_router = APIRouter(prefix="/asyncio")

#Using async for DB calls using asyncio
@asyncio_router.get("/get_customer")
async def get_customer(customer_id: int, db: Session = Depends(get_db)):
      customer = await asyncio.to_thread(CustomerService.get_customer_by_id, db, customer_id)
      return customer


@asyncio_router.get("/get_external_url")
async def external_url_data(request: Request):
      try:
            client = request.app.state.http_client
            value = await client.get("https://jsonplaceholder.typicode.com/todos/1")
            return value.json()
      except Exception:
            raise

