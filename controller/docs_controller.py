from fastapi import Header, Body
from fastapi import APIRouter, HTTPException
from database import SessionLocal


session = SessionLocal()
docs_router = APIRouter()

# Query params
@docs_router.get("/test-route/")
def test_route(limit: int = 10, search: str = "test"):
    return limit, search

#Path params
@docs_router.get("/test_path_params/{param_id}")
def test_path_params(param_id: int):
    return param_id

#Header params
@docs_router.get("/header_params")
def header_params(content_type: str | None = Header(None)):
    return content_type

#Body params without pydantic
@docs_router.post("/body_params")
def body_params(name: str = Body(...)):
    return name


#Exception handling with inbuilt functions
@docs_router.get("/exception_handling/{user_id}")

def exception_handling(user_id: int):
    fake_users = {1: "John", 2: "Alice"}

    if id not in fake_users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )



@docs_router.get("/path_params_test/{user_id}")
def query_params_test(user_id: bool):
    return user_id
