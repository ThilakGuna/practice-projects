from celery_app import celery_app

@celery_app.task
def add_numbers_job(a,b):
      return a+b

#countdown - After how much time does the task should be executed again
#max_retries - How many times the task should be retried
#bind=true - This binds the task to be used as self.retry. If bind=true is not added, self.retry will not work
#exc - The error that is received should be passed to log the error when the task is executed
@celery_app.task(bind=True, max_retries=3)
def retry_job(self):
      try:
            print("into try block")
            result = 10/0
            return result
      except Exception as exc:
            raise self.retry(exc=exc, countdown=5)
      

@celery_app.task
def subtraction_job(a, b):
      return a - b


@celery_app.task(rate_limit="1/m")
def expiry_with_eta_job():
      return 10 + 10
