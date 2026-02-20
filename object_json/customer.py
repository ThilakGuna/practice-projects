from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from typing import Optional



class CustomerInput(BaseModel):
    email: str
    username: str = Field(..., min_length=4)
    full_name: str
    location: str | None = None
    address: str | None = None
    phone_number: Optional[str] = None
    logged_in_with_oauth: bool

    @model_validator(mode="after")
    def validate_phone_number(self):
        if not self.logged_in_with_oauth and not self.phone_number:
            raise ValueError("Phone number can't be blank")

        return self





    #A class can be included for validation for a column, for example a json column validation can be handled as a class
    # json_column: JsonClass

class CustomerOutput(BaseModel):
    email: str 
    username: str
    full_name: str
    location: str | None = None
    address: str | None = None
    phone_number: str
    created_at: datetime | None = None

    class Config:
        from_attributes = True


# class JsonClass():
#     name: str
#     age: str