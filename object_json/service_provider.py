from pydantic import BaseModel

class ServiceProviderResponse(BaseModel):
    id: int
    name: str
    location: str
    rating: int

    class Config:
        from_attributes = True