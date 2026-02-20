from .admin_controller import admin_router
from .bookings_controller import booking_router
from .customers_controller import customer_router
from .docs_controller import docs_router
from .employees_controller import employee_router
from .registration_controller import registration_router
from .service_controller import service_router
from .service_providers_controller import service_provider_router
from .async_controller import async_router
from .asyncio_controller import asyncio_router
from .files_controller import files_router
from .background_tasks_controller import background_tasks_router
from .celery_controller import celery_router

def register_routers(app):
      app.include_router(admin_router)
      app.include_router(booking_router)
      app.include_router(customer_router)
      app.include_router(docs_router)
      app.include_router(employee_router)
      app.include_router(registration_router)
      app.include_router(service_router)
      app.include_router(service_provider_router)
      app.include_router(async_router)
      app.include_router(asyncio_router)
      app.include_router(files_router)
      app.include_router(background_tasks_router)
      app.include_router(celery_router)
      