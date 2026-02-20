Pydantic can be used for input validation, serialization etc.,

Input validation:
Declare a class and use the class when receiving the payload as user: ClassName
Inside the input validation class, Class Config is used.
extra="forbid" inside the validation class is used to ignore and throw error for unknown fields.
extra = "ignore" simply ignores the unknown fields
extra = "allow" simply allows the fields

####################################################

Types of input validation:

Simple Validation:
class User(BaseModel):
    id: int
    name: str
    email: EmailStr

By importing and using simple EmailStr, it validates email


####################################################
Field level validation using Field():

class Product(BaseModel):
    name: str = Field(..., min_length=3, max_length=20)
    price: float = Field(..., gt=0, description="Price must be positive")


####################################################
Custom validation with field validator:

class Signup(BaseModel):
    username: str
    password: str

    @field_validator("password")
    def password_strength(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters long")
        return v


####################################################
Cross field validation:
class Booking(BaseModel):
    start_time: int
    end_time: int

    @model_validator(mode="after")
    def check_time(cls, values):
        if values.end_time <= values.start_time:
            raise ValueError("End time must be after start time")
        return values        



####################################################
Response using Pydantic:

In the api endpoint, use response_model = ClassName, this will structure the response according to the class configured.

class Config:
        from_attributes = True
is used to read the object with the class for sending response


####################################################
To change a single field, use @field_serializer("attribute_name") and add a method inside the class.

    @field_serializer("profile_pic")
    def full_profile_pic_url(self, pic: str | None):
        if not pic:
            return "https://example.com/default.png"
        return f"https://cdn.example.com/{pic}"


####################################################
We can serialize using the class when we are not inside a fastapi route too.