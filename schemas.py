from pydantic import BaseModel, Field, EmailStr, validator

class CustomerCreate(BaseModel):
    email: str
    username: str
    full_name: str
    phone_number: str
    location: str
    address: str

    @validator("email")
    def validate_email(cls, v):
        if not v.endswith("@gmail.com"):
            raise ValueError("Email must end with @gmail.com")
        return v

