from fastapi import FastAPI, BackgroundTasks, APIRouter
from database import SessionLocal


background_tasks_router = APIRouter(prefix="/background_tasks")

@background_tasks_router.get("/login")
def login(background_tasks: BackgroundTasks):
      background_tasks.add_task(add_numbers, 2, 3)
      return {"message": "Request received"}


def add_numbers(a, b):
      print(a+b)

