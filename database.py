from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from sqlalchemy.orm import Session

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


#This is the base class where the other classes will be created from this base class.
Base = declarative_base()


# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

def get_db():
      with Session(engine) as session:
        yield session




#Async session and engine

# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
# from collections.abc import AsyncGenerator


# DATABASE_URL = "postgresql+asyncpg://neondb_owner:npg_Nk5t1chJegdo@ep-frosty-waterfall-adnjr3lv-pooler.c-2.us-east-1.aws.neon.tech/neondb"

# engine = create_async_engine(
#     DATABASE_URL,
#     echo=True,  # optional
#     future=True
# )

# SessionLocal = async_sessionmaker(
#     bind=engine,
#     expire_on_commit=False,
#     class_=AsyncSession
# )


# async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
#     async with SessionLocal() as session:
#         yield session


