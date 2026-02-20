from fastapi import FastAPI, Request, HTTPException
from controller import customers_controller
from controller import registration_controller
from controller import service_controller
from controller import service_providers_controller
from controller import bookings_controller
from controller import employees_controller
from controller import docs_controller
# from controller import async_controller
import jwt
from fastapi.responses import JSONResponse
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel, EmailStr
from dotenv import load_dotenv
import os
from fastapi.staticfiles import StaticFiles
from utils.password_utils import Hasher, Token
from controller import register_routers
import httpx

load_dotenv()



app = FastAPI()
register_routers(app)
app.mount("/uploads", StaticFiles(directory="uploads"), name="employee_images")


EXEMPT_PATHS = ["/", "/login", "/signup", "/docs", "/openapi.json", "/login/google", "/auth/google/callback"]


# Middleware should return object as response. Not dict or string.
# @app.middleware("http")
async def verify_jwt_token(request: Request, call_next):

    print("request", request.url.path)

    if request.url.path in EXEMPT_PATHS:
        return await call_next(request)

    auth = request.headers.get("Authorization")

    if not auth:
        return JSONResponse(status_code=401, content={"detail": "Missing token"})
    
    scheme, _, token = auth.partition(" ")
    if scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="Invalid auth scheme")
    
    else:
        user = Token.verify_token(token)
        if user is not None:
            response = await call_next(request)
        return response
        


#For handling async request for external api calls
@app.on_event("startup")
async def startup():
    app.state.http_client = httpx.AsyncClient()

@app.on_event("shutdown")
async def shutdown():
    await app.state.http_client.aclose()

