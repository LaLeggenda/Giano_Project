from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from Login.registration import register_user
from Login.database import DatabaseUsers
from Login.login import login_user
from core.token_manager import TokenManager
from api.api_authentication import get_current_user



app = FastAPI(
    title="GIANO API",
    description="GIANO - Modular Business Platform",
    version="0.1.0",
    root_path="/proxy/8000"
)

@app.post(
    "/identity/me",
    status_code=200,
    responses={
        401: {"description": "Unauthorized"}
    }
)

def identity_me(current_user = Depends(get_current_user)):
    return {
        "success": True,
        "user": {
            "userid": current_user.userid,
            "username": current_user.username,
            "email": current_user.email,
            "first_name": current_user.first_name,
            "last_name": current_user.last_name,
            "role": current_user.role,
            "is_active": current_user.is_active
        }
    }

class RefreshTokenRequest(BaseModel):
    refresh_token: str
    

@app.post(
    "/identity/refresh",
    status_code=200,
    responses={
        401: {"description": "Invalid, expired or revoked refresh token"}
    }
)
def refresh(request: RefreshTokenRequest):
    tm = TokenManager()

    result = tm.refresh_tokens(request.refresh_token)

    if not result["success"]:
        raise HTTPException(
            status_code=401,
            detail=result["message"]
        )

    return {
        "success": True,
        "message": result["message"],
        "tokens": {
            "access_token": result["access_token"],
            "refresh_token": result["refresh_token"],
            "token_type": "bearer"
        }
    }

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

    user, tokens, message = login_user(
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
        "message": message,
        "tokens": {
            "access_token": tokens["access_token"],
            "refresh_token": tokens["refresh_token"],
            "token_type": "bearer"
        }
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