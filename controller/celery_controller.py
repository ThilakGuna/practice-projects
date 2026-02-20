from fastapi import APIRouter
from database import SessionLocal
from celery_jobs.test_job import add_numbers_job, retry_job, subtraction_job, expiry_with_eta_job
from celery.result import AsyncResult
from celery_app import celery_app
from datetime import datetime, timedelta



celery_router = APIRouter(prefix="/celery")
session = SessionLocal()


@celery_router.get("/add_numbers")
def add_numbers():
      # task = add_numbers_job.delay(a = 10, b = 20)
      task = add_numbers_job.apply_async(args=(10,20), queue="default")
      return {"task_id": task.id }

@celery_router.get("/get_task_status")
def get_task_status(task_id: str):
      result = AsyncResult(task_id, app=celery_app)
      return result.status

@celery_router.get("/retry_job")
def retry_task():
      result = retry_job.apply_async()
      return result.id


@celery_router.get("/subtraction")
def subtraction():
      task = subtraction_job.apply_async(args=(5,2), queue = "calculation")
      return task.id


@celery_router.get("/expiry_with_eta")
def expiry_with_eta():
      # eta_time = datetime.utcnow() + timedelta(minutes=2)
      task = expiry_with_eta_job.apply_async(expires=300, queue="calculation")
      return task.id
