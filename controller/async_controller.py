from fastapi import Depends, APIRouter
from sqlalchemy import select
# from database import get_async_db
from models import Customer
import asyncio

# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession


async_router = APIRouter()

# @router.get("/customers_async")
# async def get_customers_async(db: AsyncSession = Depends(get_async_db)):
#     result = await db.execute(select(Customer))
#     return result.scalars().all()

@async_router.get("/wait")
async def wait():
    print("Start")
    await asyncio.sleep(5)
    print("End")
    return {"message": "done"}

