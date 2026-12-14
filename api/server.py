from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from Login.registration import register_user
from Login.database import DatabaseUsers
from Login.login import login_user



app = FastAPI(
    title="GIANO API",
    description="GIANO - Modular Business Platform",
    version="0.1.0",
    root_path="/proxy/8000"
)
class LoginRequest(BaseModel):
    username: str
    password: str
    

@app.post(
    "/identity/login",
    status_code=200,
    responses={
        401: {"description": "Invalid username or password"}
    }
)
def login(request: LoginRequest):
    database = DatabaseUsers()

    user, message = login_user(
        request.username,
        request.password,
        database
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail=message
        )

    return {
        "success": True,
        "message": message
    }


class RegistrationRequest(BaseModel):
    username: str
    email: str
    password: str
    first_name: str
    last_name: str


@app.post(
    "/identity/register",
    status_code=201,
    responses={
        409: {"description": "Username or email already registered"}
    }
)
def register(request: RegistrationRequest):
    database = DatabaseUsers()

    user, message = register_user(
        request.username,
        request.email,
        request.password,
        request.first_name,
        request.last_name,
        database
    )
    if user is None:
        raise HTTPException(
            status_code=409,
            detail=message
    )

    return {
        "success": True,
        "message": message
    }


@app.get("/")
def root():
    return {
        "application": "GIANO",
        "status": "online",
        "version": "0.1.0"
    }