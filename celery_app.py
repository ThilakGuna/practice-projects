from celery import Celery
from kombu import Queue


celery_app = Celery(
    "my_celery_app",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1"
)

celery_app.conf.task_queues = (
    Queue("default"),
    Queue("calculation")
)

import celery_jobs.booking_email
import celery_jobs.test_job






#================================================================================
# Infos:

#Assuming a job is created after 10 seconds delay with apply_async
#Celery creates a message with the method and details we called.
#Celery sends the message to redis
#The celery worker picks up the task from redis
#Celery worker picks the job immediately, but executes after the time.


#To run celery
# celery -A celery_app.celery_app worker --loglevel=info

#To run redis
#redis-server

#To run flower
# celery -A celery_app flower


# To start celery worker to listen for a specific queue
# celery -A celery_app.celery_app worker --loglevel=info -Q calculation


# To start celery worker to listen for a multiple queue
# celery -A celery_app.celery_app worker --loglevel=info -Q calculation,default


#To listen to multiple queues
#celery -A celery_app.celery_app worker --loglevel=info



#To create a worker for a specific queue
#celery -A celery_app.celery_app worker -Q default,calculation -c 4 -n high_priority@%h --loglevel=info

# Explanation of the command
# -Q  -> To mention the queues ( There should be no space between queue names)
# -c  -> concurrency ( how many tasks can the worker execute at a time. Optional)
# -n  -> To name the queue (@%h refers to the host of the worker. This is added to avoid name issues when starting worker in local and other environment)

# By using this command for multiple queues, we can create multiple workers for multiple queues.