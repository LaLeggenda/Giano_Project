from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from Login.database import DatabaseUsers
from core.token_manager import TokenManager


security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials

    token_manager = TokenManager()

    payload = token_manager.verify_token(token, "access")

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token",
            headers={"WWW-Authenticate": "Bearer"}
        )
    userid = payload.get("sub") 
    db= DatabaseUsers()
    user = db.search_user_by_id(userid)

    if user is None:
        raise HTTPException(
        status_code=401,
        detail="User not found",
        headers={"WWW-Authenticate": "Bearer"}
        )

    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="User inactive"
        )
   
    return user