import os
import jwt
import uuid
from datetime  import datetime, timedelta, timezone
from dotenv import load_dotenv
from core.refresh_token import RefreshToken
from Login.database import DatabaseRefreshTokens

load_dotenv()
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
if not JWT_SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY not configured")
JWT_ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

class TokenManager:
    def generate_access_token(self, user):
        now = datetime.now(timezone.utc)
        payload ={
            "sub": str(user.userid),
            "role": user.role,
            "type": "access",
            "iat": now,
            "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

        }

        token = jwt.encode(
            payload,
            JWT_SECRET_KEY,
            algorithm = JWT_ALGORITHM
        )

        return token

    def generate_refresh_token(self, user):
        now = datetime.now(timezone.utc)
        jti = str(uuid.uuid4())
        exp = now + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        payload ={
            "sub": str(user.userid),
            "role": user.role,
            "type":"refresh",
            "iat": now,
            "jti": jti,
            "exp": exp

        }

        token = jwt.encode(
            payload,
            JWT_SECRET_KEY,
            algorithm = JWT_ALGORITHM
        )

        refresh_token = RefreshToken(
            _jti=jti,
            _userid=str(user.userid),
            _expires_at=exp,
            _is_revoked=False
        )
        DatabaseRefreshTokens().add_refresh_token(refresh_token)
        return token
    
    def verify_token(self, token, expected_type):
        try:
            payload = jwt.decode(
                token,
                JWT_SECRET_KEY,
                algorithms =[JWT_ALGORITHM]
            )

            if payload.get("type") != expected_type:
                return None
            return payload
        except jwt.InvalidTokenError:
            return None

   
