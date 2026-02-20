from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime

class BookingResponse(BaseModel):
    id: int
    service_provider_id: int
    service_id: int
    status: str
    customer_id: int
    customer_address: str
    comments: str | None = None
    employee_id: int | None = None
    total_cost: Decimal | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None

    model_config = {"from_attributes": True}


class CreateBooking(BaseModel):
    service_provider_id: int
    service_id: int
    status: str | None = None
    customer_id: int
    customer_address: str
    comments: str | None = None
    employee_id: int | None = None
    total_cost: Decimal | None = None
    start_time: datetime  | None = None
    end_time: datetime | None = None
    
