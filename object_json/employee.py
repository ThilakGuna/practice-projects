from pydantic import BaseModel, field_serializer

class EmployeeResponse(BaseModel):
    id: int
    name: str
    contact_number: str
    profile_picture: str
    service_provider_id: int
    service_id: int
    email: str
    address: str

    class Config:
        from_attribute = True

    # value: str -> Input as str
    # -> str -> Output as str
    @field_serializer("profile_picture")    
    def profile_picture_url(self, value: str) -> str :
        base_url = "http://localhost:8000"
        return f"{base_url}/{self.profile_picture}"

