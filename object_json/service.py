from pydantic import BaseModel
from decimal import Decimal


class ServiceResponse(BaseModel):
    id: int
    name: str
    service_provider_id: int
    cost_per_hour: Decimal | None = None

    class Config:
        from_attributes = True